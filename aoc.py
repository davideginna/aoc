"""Helper per Advent of Code: lettura input, download testi, invio risposte.

Uso da riga di comando (dalla radice del repository):
    python3 aoc.py day YEAR DAY                 # inizia un giorno: input, testo, dayDD.py
    python3 aoc.py download YEAR                # scarica input e testi di tutti i giorni
    python3 aoc.py text YEAR DAY                # scarica e stampa il testo del giorno
    python3 aoc.py submit YEAR DAY LEVEL ANS    # invia la risposta (LEVEL = 1 o 2)

Ogni anno ha una cartella (es. 2024/) con le soluzioni dayDD.py e, non versionate,
input/ e puzzles/. Le soluzioni si eseguono come modulo: python3 -m 2024.day01

Il cookie di sessione viene letto da .aoc_session (mai committarlo).
Ogni invio viene registrato in answers.json, per non reinviare risposte
già rifiutate (AoC applica attese crescenti dopo risposte sbagliate).

`day` e ogni risposta giusta inviata con `submit` avvisano se ci sono
soluzioni dayDD.py non ancora committate: un file mai versionato si perde.
"""

import fcntl
import html
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
USER_AGENT = "aoc-local-solver (personal use)"
ANSWERS_FILE = ROOT / "answers.json"
# Intervallo minimo tra due richieste al sito, valido per tutti i processi.
# Troppe richieste ravvicinate fanno bannare l'IP (HTTP 403) per ore.
MIN_SECONDS_BETWEEN_REQUESTS = 5
REQUEST_LOCK_FILE = ROOT / ".request.lock"


def year_dir(year: int) -> Path:
    """Cartella che contiene soluzioni, input/ e puzzles/ per l'anno indicato."""
    return ROOT / str(year)


def read_input(day: int, year: int) -> str:
    """Restituisce l'input grezzo del giorno (senza modificare gli spazi)."""
    return (year_dir(year) / "input" / f"day{day:02d}.txt").read_text()


def _wait_for_request_slot(lock) -> None:
    """Con il lock già acquisito, attende finché dall'ultima richiesta (di
    qualunque processo) non sono passati MIN_SECONDS_BETWEEN_REQUESTS secondi.
    L'ora dell'ultima richiesta è salvata nel file di lock stesso."""
    lock.seek(0)
    content = lock.read().strip()
    last_request = float(content) if content else 0.0
    delay = last_request + MIN_SECONDS_BETWEEN_REQUESTS - time.time()
    if delay > 0:
        time.sleep(delay)
    lock.seek(0)
    lock.truncate()
    lock.write(str(time.time()))
    lock.flush()


def _request(url: str, data: bytes | None = None) -> str:
    with open(REQUEST_LOCK_FILE, "a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        _wait_for_request_slot(lock)
    return _send_request(url, data)


def _send_request(url: str, data: bytes | None = None) -> str:
    cookie = (ROOT / ".aoc_session").read_text().strip()
    req = urllib.request.Request(
        url, data=data, headers={"Cookie": f"session={cookie}", "User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode()


def _articles_as_text(page: str) -> list[str]:
    articles = re.findall(r"<article.*?</article>", page, re.S)
    return [html.unescape(re.sub(r"<[^>]+>", "", a)) for a in articles]


def fetch_puzzle(day: int, year: int) -> str:
    """Scarica la pagina del giorno, la salva in puzzles/ e restituisce il testo."""
    page = _request(f"https://adventofcode.com/{year}/day/{day}")
    folder = year_dir(year) / "puzzles"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"day{day:02d}.html").write_text(page)
    return "\n\n".join(_articles_as_text(page))


def download_year(year: int, days: int = 25) -> None:
    """Scarica input e testi di tutti i giorni (con una pausa tra le richieste)."""
    folder = year_dir(year) / "input"
    folder.mkdir(parents=True, exist_ok=True)
    for day in range(1, days + 1):
        text = _request(f"https://adventofcode.com/{year}/day/{day}/input")
        (folder / f"day{day:02d}.txt").write_text(text)
        fetch_puzzle(day, year)


def fetch_input(day: int, year: int) -> Path:
    """Scarica l'input del giorno in input/dayDD.txt, se non c'è già (o è vuoto)."""
    path = year_dir(year) / "input" / f"day{day:02d}.txt"
    if not path.exists() or not path.read_text().strip():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_request(f"https://adventofcode.com/{year}/day/{day}/input"))
    return path


# Scheletro di una nuova soluzione: stessa forma dei giorni già risolti.
# Le parentesi graffe doppie restano singole dopo format().
SOLUTION_TEMPLATE = '''"""{year} Day {day}: {title}

TODO: riassunto del problema e idea della soluzione. Se la soluzione sfrutta
una proprietà dell'input non garantita dal testo, scriverla qui e verificarla.
"""
from aoc import read_input


def parse(text: str):
    return text.splitlines()


def part1(text: str):
    data = parse(text)
    raise NotImplementedError


def part2(text: str):
    data = parse(text)
    raise NotImplementedError


EXAMPLE = """\\
"""


if __name__ == "__main__":
    # assert part1(EXAMPLE) == ...
    data = read_input({day}, {year})
    print("part1:", part1(data))
    # print("part2:", part2(data))
'''


def create_solution(day: int, year: int, title: str) -> Path:
    """Crea YEAR/dayDD.py dallo scheletro; un file già esistente non viene toccato."""
    path = year_dir(year) / f"day{day:02d}.py"
    if not path.exists():
        path.write_text(SOLUTION_TEMPLATE.format(year=year, day=day, title=title))
    return path


def uncommitted_solutions() -> list[str]:
    """Soluzioni dayDD.py non tracciate o con modifiche non committate."""
    status = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", "*/day*.py"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [line[3:] for line in status.splitlines()]


def warn_uncommitted() -> None:
    files = uncommitted_solutions()
    if files:
        print("ATTENZIONE: soluzioni non committate:", ", ".join(files), file=sys.stderr)


def start_day(day: int, year: int) -> None:
    """Prepara un nuovo giorno: avviso, input, testo e scheletro della soluzione."""
    warn_uncommitted()
    fetch_input(day, year)
    text = fetch_puzzle(day, year)
    title = re.search(r"--- Day \d+: (.+?) ---", text)
    path = create_solution(day, year, title.group(1) if title else "TODO")
    print(text)
    print(f"\nsoluzione: {path.relative_to(ROOT)}   esegui: python3 -m {year}.day{day:02d}")


def _load_answers() -> list[dict]:
    if ANSWERS_FILE.exists():
        return json.loads(ANSWERS_FILE.read_text())
    return []


def submit(day: int, level: int, answer, year: int) -> str:
    """Invia una risposta e restituisce l'esito; evita duplicati già registrati.

    Un lock su file serializza gli invii: più processi possono chiamare submit
    in parallelo senza corrompere answers.json né sovrapporsi sul sito."""
    with open(ROOT / ".submit.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _submit_locked(day, level, str(answer), year)


def _submit_locked(day: int, level: int, answer: str, year: int) -> str:
    log = _load_answers()
    for entry in log:
        same = (entry["year"], entry["day"], entry["level"], entry["answer"])
        if same == (year, day, level, answer) and entry["result"] in ("right", "wrong"):
            return f"già inviata in precedenza: {entry['result']} ({entry['message']})"

    url = f"https://adventofcode.com/{year}/day/{day}/answer"
    data = urllib.parse.urlencode({"level": level, "answer": answer}).encode()
    message = " ".join(_articles_as_text(_request(url, data))).strip()

    # Se AoC chiede di aspettare meno di due minuti, attende e riprova (max 3 volte).
    for _ in range(3):
        wait = re.search(r"You have (?:(\d+)m )?(\d+)s left to wait", message)
        if not wait or int(wait.group(1) or 0) >= 2:
            break
        time.sleep(int(wait.group(1) or 0) * 60 + int(wait.group(2)) + 1)
        message = " ".join(_articles_as_text(_request(url, data))).strip()

    if "That's the right answer" in message:
        result = "right"
    elif "That's not the right answer" in message:
        result = "wrong"
    elif "You gave an answer too recently" in message:
        result = "too_recent"
    elif "You don't seem to be solving the right level" in message:
        result = "wrong_level"
    else:
        result = "unknown"

    log.append({"year": year, "day": day, "level": level, "answer": answer,
                "result": result, "message": message[:300]})
    ANSWERS_FILE.write_text(json.dumps(log, indent=2))
    return f"{result}: {message[:300]}"


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    command, year = sys.argv[1], int(sys.argv[2])
    if command == "day":
        start_day(int(sys.argv[3]), year)
    elif command == "download":
        download_year(year)
    elif command == "text":
        print(fetch_puzzle(int(sys.argv[3]), year))
    elif command == "submit":
        outcome = submit(int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], year)
        print(outcome)
        if outcome.startswith("right"):
            warn_uncommitted()
    else:
        sys.exit(__doc__)
