```
                        ★
                       /o\
                      /*~*\
                     /~o~*~\               _       _                 _            __
                    /*~*~o~*\             /_\   __| |_ _____ _ _  __| |_   ___   / _|
                   /~o~*~*~o~\           / _ \ / _` \ V / -_) ' \/ _|  _| / _ \ |  _|
                  /*~*~o~*~*~*\         /_/ \_\\__,_|\_/\___|_||_\__|\__| \___/ |_|
                 /~o~*~*~o~*~o~\            ___         _
                /*~*~o~*~*~o~*~*\          / __|___  __| |___
               /~o~*~*~o~*~*~o~*~\        | (__/ _ \/ _` / -_)
                       |||                 \___\___/\__,_\___|
               ~~~~~~~~~~~~~~~~~~~~~
```

<div align="center">

**Le sue soluzioni ad [Advent of Code](https://adventofcode.com), in Python 3 puro.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Dipendenze](https://img.shields.io/badge/dipendenze-zero-success)
![Stelle](https://img.shields.io/badge/stelle-548%20⭐-gold)
![Licenza](https://img.shields.io/badge/licenza-MIT-blue)

</div>

---

## 🎁 Anni

| Anno | Stelle | Progresso | |
|:---:|:---:|---|---|
| [**2026**](2026/) | 24/24 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★` | 12 giorni, rifornimenti al laboratorio di Babbo Natale |
| [**2025**](2025/) | 24/24 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★` | 12 giorni, nuovo formato |
| [**2024**](2024/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | alla ricerca dello Storico Capo |
| [**2023**](2023/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | produzione globale di neve |
| [**2022**](2022/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | spedizione nella giungla |
| [**2021**](2021/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | le chiavi della slitta in fondo al mare |
| [**2020**](2020/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | vacanza tropicale |
| [**2019**](2019/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | Intcode e il Sistema Solare |
| [**2018**](2018/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | viaggi nel tempo |
| [**2017**](2017/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | dentro il computer di Babbo Natale |
| [**2016**](2016/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | contro Easter Bunny |
| [**2015**](2015/) | 50/50 ⭐ | `★★★★★★★★★★★★★★★★★★★★★★★★★` ×2 | dove tutto è cominciato |

Ogni cartella d'anno ha il suo README con la tabella dei giorni e la tecnica usata.

## 🦌 Come eseguire

Requisiti: Python 3.10 o superiore, nessuna dipendenza esterna.

```bash
# dalla radice del repository
python3 -m 2024.day01
# part1: ...
# part2: ...
```

Ogni soluzione verifica prima gli esempi del testo con degli `assert`, poi stampa le
risposte sul proprio input.

### Input personali

Gli input **non sono inclusi**: Advent of Code chiede di non ridistribuirli.
Per scaricare i tuoi:

1. da loggato su adventofcode.com, copia il valore del cookie `session`;
2. salvalo nel file `.aoc_session` nella radice (è già in `.gitignore`);
3. lancia:

```bash
python3 aoc.py day 2024 5             # inizia un giorno: input, testo e 2024/day05.py
python3 aoc.py download 2024          # input e testi di tutti i giorni
python3 aoc.py text 2024 5            # testo di un giorno
python3 aoc.py submit 2024 5 1 1234   # invia una risposta (anno, giorno, parte, risposta)
```

`day` crea lo scheletro della soluzione solo se il file non esiste ancora.
`day` e ogni risposta giusta inviata con `submit` avvisano se ci sono file
`dayDD.py` non tracciati o non committati.

## 🎄 Struttura

```
.
├── aoc.py            # helper: lettura input, download, invio risposte
├── 2023/
│   ├── README.md     # tabella dei giorni
│   ├── day01.py      # parse() / part1() / part2() + assert sugli esempi
│   ├── ...
│   ├── input/        # (non versionato) input personali
│   └── puzzles/      # (non versionato) testi scaricati
├── 2015/
├── 2016/            # include assembunny.py (interprete condiviso)
├── ...
├── 2018/            # include elfcode.py (istruzioni condivise)
├── 2019/            # include intcode.py, il computer condiviso dai giorni Intcode
├── ...
├── 2025/
└── 2026/
```

Ogni `dayDD.py` segue lo stesso schema:

```python
def parse(text): ...     # testo grezzo -> strutture dati
def part1(data): ...
def part2(data): ...

if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == ...   # esempio del testo
    data = parse(read_input(DAY, YEAR))
    print("part1:", part1(data))
    print("part2:", part2(data))
```

Quando una soluzione si basa su una proprietà dell'input reale non garantita dal
testo (cicli, struttura di un circuito, periodicità...), la docstring lo dice
esplicitamente e, dove possibile, un `assert` la verifica.

## ❄️ Licenza

[MIT](LICENSE). I testi dei puzzle e gli input appartengono a
[Eric Wastl](https://adventofcode.com/about) e non sono inclusi.

<div align="center">

```
  *    .  ❄   *   .    *   ❄    .   *    .  ❄   *
     Buon Natale e buon coding!  🎅
  .   *   ❄   .    *   .   ❄   *    .   *   ❄   .
```

</div>
