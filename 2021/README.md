# 🎄 Advent of Code 2021

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2021  ❄
              /~o~*~\
             /*~*~o~*\        Chiavi della slitta recuperate dal fondale!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2021.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Sonar Sweep](https://adventofcode.com/2021/day/1) | ⭐⭐ | [day01.py](day01.py) | finestre scorrevoli |
| 02 | [Dive!](https://adventofcode.com/2021/day/2) | ⭐⭐ | [day02.py](day02.py) | comandi con mira (aim) |
| 03 | [Binary Diagnostic](https://adventofcode.com/2021/day/3) | ⭐⭐ | [day03.py](day03.py) | bit più comuni + filtraggio |
| 04 | [Giant Squid](https://adventofcode.com/2021/day/4) | ⭐⭐ | [day04.py](day04.py) | bingo: prima e ultima cartella vincente |
| 05 | [Hydrothermal Venture](https://adventofcode.com/2021/day/5) | ⭐⭐ | [day05.py](day05.py) | segmenti orizzontali, verticali e a 45° |
| 06 | [Lanternfish](https://adventofcode.com/2021/day/6) | ⭐⭐ | [day06.py](day06.py) | **conteggio per timer** invece della simulazione |
| 07 | [The Treachery of Whales](https://adventofcode.com/2021/day/7) | ⭐⭐ | [day07.py](day07.py) | costo minimo su tutte le posizioni |
| 08 | [Seven Segment Search](https://adventofcode.com/2021/day/8) | ⭐⭐ | [day08.py](day08.py) | deduzione dei segmenti per insiemi |
| 09 | [Smoke Basin](https://adventofcode.com/2021/day/9) | ⭐⭐ | [day09.py](day09.py) | minimi locali + flood fill dei bacini |
| 10 | [Syntax Scoring](https://adventofcode.com/2021/day/10) | ⭐⭐ | [day10.py](day10.py) | stack di parentesi |
| 11 | [Dumbo Octopus](https://adventofcode.com/2021/day/11) | ⭐⭐ | [day11.py](day11.py) | propagazione dei flash a catena |
| 12 | [Passage Pathing](https://adventofcode.com/2021/day/12) | ⭐⭐ | [day12.py](day12.py) | DFS dei percorsi nel grafo delle grotte |
| 13 | [Transparent Origami](https://adventofcode.com/2021/day/13) | ⭐⭐ | [day13.py](day13.py) | piegature + **lettura automatica delle lettere** |
| 14 | [Extended Polymerization](https://adventofcode.com/2021/day/14) | ⭐⭐ | [day14.py](day14.py) | **conteggio delle coppie** invece della stringa |
| 15 | [Chiton](https://adventofcode.com/2021/day/15) | ⭐⭐ | [day15.py](day15.py) | **Dijkstra** sulla mappa espansa 5x5 |
| 16 | [Packet Decoder](https://adventofcode.com/2021/day/16) | ⭐⭐ | [day16.py](day16.py) | parser ricorsivo di pacchetti binari |
| 17 | [Trick Shot](https://adventofcode.com/2021/day/17) | ⭐⭐ | [day17.py](day17.py) | simulazione su velocità iniziali limitate |
| 18 | [Snailfish](https://adventofcode.com/2021/day/18) | ⭐⭐ | [day18.py](day18.py) | numeri snailfish come liste annidate (explode/split) |
| 19 | [Beacon Scanner](https://adventofcode.com/2021/day/19) | ⭐⭐ | [day19.py](day19.py) | allineamento di scanner su 24 orientamenti |
| 20 | [Trench Map](https://adventofcode.com/2021/day/20) | ⭐⭐ | [day20.py](day20.py) | automa su immagine infinita con sfondo che lampeggia |
| 21 | [Dirac Dice](https://adventofcode.com/2021/day/21) | ⭐⭐ | [day21.py](day21.py) | DP sugli universi del dado di Dirac |
| 22 | [Reactor Reboot](https://adventofcode.com/2021/day/22) | ⭐⭐ | [day22.py](day22.py) | **inclusione-esclusione** su cuboidi con segno |
| 23 | [Amphipod](https://adventofcode.com/2021/day/23) | ⭐⭐ | [day23.py](day23.py) | **Dijkstra** sugli stati degli anfipodi |
| 24 | [Arithmetic Logic Unit](https://adventofcode.com/2021/day/24) | ⭐⭐ | [day24.py](day24.py) | **analisi dell'ALU**: pila in base 26, vincoli tra cifre |
| 25 | [Sea Cucumber](https://adventofcode.com/2021/day/25) | ⭐⭐ | [day25.py](day25.py) | simulazione su griglia toroidale |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
