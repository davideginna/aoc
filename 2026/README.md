# 🎄 Advent of Code 2026

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2026  ❄
              /~o~*~\
             /*~*~o~*\        Rifornimenti consegnati al laboratorio!
            /~o~*~*~o~\       24/24 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2026.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ⭐⭐ | [day01.py](day01.py) | `Counter`: i tre ID più e meno frequenti |
| 02 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | ⭐⭐ | [day02.py](day02.py) | ciclo di colori + scelta **greedy** della mossa più lunga |
| 03 | [Foggy Forest](https://adventofcode.com/2026/day/3) | ⭐⭐ | [day03.py](day03.py) | quadrati di alberi, anche ruotati, dai **vettori dei lati** |
| 04 | [Perilous Pier](https://adventofcode.com/2026/day/4) | ⭐⭐ | [day04.py](day04.py) | periodo minimo di un codice a barre con lacune |
| 05 | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | ⭐⭐ | [day05.py](day05.py) | stati raggiungibili del microonde (BFS) |
| 06 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ⭐⭐ | [day06.py](day06.py) | griglia ricostruita dalle adiacenze + trasformazione nel piano |
| 07 | [Lava Flows](https://adventofcode.com/2026/day/7) | ⭐⭐ | [day07.py](day07.py) | istruzioni come **sistema lineare** risolto con Gauss-Jordan su frazioni |
| 08 | [Word Pass](https://adventofcode.com/2026/day/8) | ⭐⭐ | [day08.py](day08.py) | stringa autoreferenziale: ogni lettera **risalita** fino al seed |
| 09 | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | ⭐⭐ | [day09.py](day09.py) | propagazione di vincoli sui collegamenti: grado 2 + **niente anelli prematuri** |
| 10 | [Icy Expanse](https://adventofcode.com/2026/day/10) | ⭐⭐ | [day10.py](day10.py) | BFS per area + **A\*** con euristica sulle coppie di robot |
| 11 | [Sprawling Warehouse](https://adventofcode.com/2026/day/11) | ⭐⭐ | [day11.py](day11.py) | programma eseguito su una **funzione di conteggio** costante a tratti |
| 12 | [Unfathomable Workshop](https://adventofcode.com/2026/day/12) | ⭐⭐ | [day12.py](day12.py) | mappa frattale riassunta per livello: **distanze tra le porte** dei blocchi (Dijkstra) |

**Totale: 24/24 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
