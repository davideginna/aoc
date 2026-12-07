# 🎄 Advent of Code 2018

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2018  ❄
              /~o~*~\
             /*~*~o~*\        Il viaggio nel tempo è finito bene!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2018.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Chronal Calibration](https://adventofcode.com/2018/day/1) | ⭐⭐ | [day01.py](day01.py) | somma + prima frequenza ripetuta |
| 02 | [Inventory Management System](https://adventofcode.com/2018/day/2) | ⭐⭐ | [day02.py](day02.py) | conteggi di lettere + ID quasi uguali |
| 03 | [No Matter How You Slice It](https://adventofcode.com/2018/day/3) | ⭐⭐ | [day03.py](day03.py) | griglia delle sovrapposizioni |
| 04 | [Repose Record](https://adventofcode.com/2018/day/4) | ⭐⭐ | [day04.py](day04.py) | minuti di sonno per guardia |
| 05 | [Alchemical Reduction](https://adventofcode.com/2018/day/5) | ⭐⭐ | [day05.py](day05.py) | reazione del polimero con uno **stack** |
| 06 | [Chronal Coordinates](https://adventofcode.com/2018/day/6) | ⭐⭐ | [day06.py](day06.py) | **Voronoi** in distanza Manhattan |
| 07 | [The Sum of Its Parts](https://adventofcode.com/2018/day/7) | ⭐⭐ | [day07.py](day07.py) | ordinamento topologico, anche con più lavoratori |
| 08 | [Memory Maneuver](https://adventofcode.com/2018/day/8) | ⭐⭐ | [day08.py](day08.py) | albero ricorsivo dalla lista |
| 09 | [Marble Mania](https://adventofcode.com/2018/day/9) | ⭐⭐ | [day09.py](day09.py) | cerchio di biglie con `deque` |
| 10 | [The Stars Align](https://adventofcode.com/2018/day/10) | ⭐⭐ | [day10.py](day10.py) | istante di minimo ingombro + **lettura delle lettere** |
| 11 | [Chronal Charge](https://adventofcode.com/2018/day/11) | ⭐⭐ | [day11.py](day11.py) | **somme prefisse 2D** |
| 12 | [Subterranean Sustainability](https://adventofcode.com/2018/day/12) | ⭐⭐ | [day12.py](day12.py) | automa 1D + salto quando lo schema si ripete traslato |
| 13 | [Mine Cart Madness](https://adventofcode.com/2018/day/13) | ⭐⭐ | [day13.py](day13.py) | carrelli e collisioni |
| 14 | [Chocolate Charts](https://adventofcode.com/2018/day/14) | ⭐⭐ | [day14.py](day14.py) | tabellone delle ricette |
| 15 | [Beverage Bandits](https://adventofcode.com/2018/day/15) | ⭐⭐ | [day15.py](day15.py) | combattimento a turni con BFS in ordine di lettura |
| 16 | [Chronal Classification](https://adventofcode.com/2018/day/16) | ⭐⭐ | [day16.py](day16.py) | deduzione degli opcode (**elfcode** condiviso) |
| 17 | [Reservoir Research](https://adventofcode.com/2018/day/17) | ⭐⭐ | [day17.py](day17.py) | acqua che cade e riempie |
| 18 | [Settlers of The North Pole](https://adventofcode.com/2018/day/18) | ⭐⭐ | [day18.py](day18.py) | automa + **rilevamento del ciclo** |
| 19 | [Go With The Flow](https://adventofcode.com/2018/day/19) | ⭐⭐ | [day19.py](day19.py) | elfcode + **analisi**: somma dei divisori |
| 20 | [A Regular Map](https://adventofcode.com/2018/day/20) | ⭐⭐ | [day20.py](day20.py) | regex → mappa delle stanze + BFS |
| 21 | [Chronal Conversion](https://adventofcode.com/2018/day/21) | ⭐⭐ | [day21.py](day21.py) | elfcode + **analisi**: ciclo dei valori |
| 22 | [Mode Maze](https://adventofcode.com/2018/day/22) | ⭐⭐ | [day22.py](day22.py) | **Dijkstra** con stato (posizione, strumento) |
| 23 | [Experimental Emergency Teleportation](https://adventofcode.com/2018/day/23) | ⭐⭐ | [day23.py](day23.py) | suddivisione dello spazio + coda di priorità |
| 24 | [Immune System Simulator 20XX](https://adventofcode.com/2018/day/24) | ⭐⭐ | [day24.py](day24.py) | battaglia + ricerca del boost minimo |
| 25 | [Four-Dimensional Adventure](https://adventofcode.com/2018/day/25) | ⭐⭐ | [day25.py](day25.py) | costellazioni con **union-find** |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
