# Changelog

Tutte le modifiche rilevanti a questo repository.
Formato basato su [Keep a Changelog](https://keepachangelog.com/it/1.1.0/).

## [Unreleased]

### Aggiunto
- `aoc.py day YEAR DAY`: scarica input e testo del giorno e crea `dayDD.py`
  da uno scheletro comune (senza sovrascrivere un file esistente).
- `aoc.py`: avviso per le soluzioni `dayDD.py` non committate, mostrato da
  `day` e dopo ogni risposta giusta inviata con `submit`.

## [1.3.0] - 2026-12-12

### Aggiunto
- **2026**: tutti i giorni completi (24/24 ⭐), giorni 7-12.

### Modificato
- **2026**: stessa struttura degli altri anni (`2026/dayDD.py` con gli esempi
  come `assert`, input in `2026/input/`); niente più cartelle per giorno.

## [1.2.0] - 2026-12-07

### Aggiunto
- **2018**, **2017**, **2016**, **2015**: tutti i giorni completi (50/50 ⭐ ciascuno).
- Moduli condivisi `2016/assembunny.py` e `2018/elfcode.py`.

### Modificato
- `aoc.py`: intervallo minimo di 5 s tra le richieste, valido tra processi
  (troppe richieste ravvicinate fanno bannare l'IP).

## [1.1.0] - 2026-12-06

### Aggiunto
- **2022**, **2021**, **2020**, **2019**: tutti i giorni completi (50/50 ⭐ ciascuno).
- **2019**: modulo condiviso `intcode.py` per il computer Intcode.
- **2026**: giorni 1-6 (struttura a cartelle con `unittest`).
- README per ogni anno con tabella dei giorni e tecniche usate.

### Modificato
- `aoc.py`: anno sempre esplicito, una cartella per anno, invii serializzati
  con un lock su file.

## [1.0.0] - 2026-12-06

### Aggiunto
- **2025**: giorni 1-12 completi (24/24 ⭐).
- **2024**: giorni 1-25 completi (50/50 ⭐).
- **2023**: giorni 1-25 completi (50/50 ⭐).
- `aoc.py`: helper per leggere gli input, scaricare input e testi, inviare
  risposte con registro locale e attesa automatica sui limiti di frequenza.
- README principale e README per anno con tabella dei giorni e tecniche usate.
- Licenza MIT, `.gitignore` (cookie, input e testi esclusi), `.editorconfig`.
