# 🎄 Advent of Code 2019

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2019  ❄
              /~o~*~\
             /*~*~o~*\        Babbo Natale salvato ai confini del Sistema Solare!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2019.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [The Tyranny of the Rocket Equation](https://adventofcode.com/2019/day/1) | ⭐⭐ | [day01.py](day01.py) | somma con carburante ricorsivo |
| 02 | [1202 Program Alarm](https://adventofcode.com/2019/day/2) | ⭐⭐ | [day02.py](day02.py) | primo interprete **Intcode** + ricerca noun/verb |
| 03 | [Crossed Wires](https://adventofcode.com/2019/day/3) | ⭐⭐ | [day03.py](day03.py) | celle dei fili come dizionari {cella: passi} |
| 04 | [Secure Container](https://adventofcode.com/2019/day/4) | ⭐⭐ | [day04.py](day04.py) | filtri sulle cifre (gruppi di cifre uguali) |
| 05 | [Sunny with a Chance of Asteroids](https://adventofcode.com/2019/day/5) | ⭐⭐ | [day05.py](day05.py) | Intcode: I/O, modi di parametro, salti |
| 06 | [Universal Orbit Map](https://adventofcode.com/2019/day/6) | ⭐⭐ | [day06.py](day06.py) | albero delle orbite + antenato comune |
| 07 | [Amplification Circuit](https://adventofcode.com/2019/day/7) | ⭐⭐ | [day07.py](day07.py) | amplificatori Intcode in serie e in retroazione (permutazioni) |
| 08 | [Space Image Format](https://adventofcode.com/2019/day/8) | ⭐⭐ | [day08.py](day08.py) | strati di pixel + **lettura automatica delle lettere** |
| 09 | [Sensor Boost](https://adventofcode.com/2019/day/9) | ⭐⭐ | [day09.py](day09.py) | Intcode completo: modo relativo, memoria estesa |
| 10 | [Monitoring Station](https://adventofcode.com/2019/day/10) | ⭐⭐ | [day10.py](day10.py) | direzioni ridotte con MCD + ordinamento per angolo |
| 11 | [Space Police](https://adventofcode.com/2019/day/11) | ⭐⭐ | [day11.py](day11.py) | robot pittore Intcode + lettura delle lettere |
| 12 | [The N-Body Problem](https://adventofcode.com/2019/day/12) | ⭐⭐ | [day12.py](day12.py) | periodi indipendenti per asse → **mcm** |
| 13 | [Care Package](https://adventofcode.com/2019/day/13) | ⭐⭐ | [day13.py](day13.py) | breakout Intcode giocato in automatico |
| 14 | [Space Stoichiometry](https://adventofcode.com/2019/day/14) | ⭐⭐ | [day14.py](day14.py) | reazioni in ordine topologico + **ricerca binaria** del FUEL |
| 15 | [Oxygen System](https://adventofcode.com/2019/day/15) | ⭐⭐ | [day15.py](day15.py) | esplorazione del labirinto con DFS + BFS |
| 16 | [Flawed Frequency Transmission](https://adventofcode.com/2019/day/16) | ⭐⭐ | [day16.py](day16.py) | FFT; parte 2 con **somme suffisse** (offset nella seconda metà) |
| 17 | [Set and Forget](https://adventofcode.com/2019/day/17) | ⭐⭐ | [day17.py](day17.py) | mappa ASCII da Intcode + programma del robot |
| 18 | [Many-Worlds Interpretation](https://adventofcode.com/2019/day/18) | ⭐⭐ | [day18.py](day18.py) | grafo delle chiavi + **Dijkstra su (posizioni, chiavi)** |
| 19 | [Tractor Beam](https://adventofcode.com/2019/day/19) | ⭐⭐ | [day19.py](day19.py) | Intcode come sonda sul raggio trattore |
| 20 | [Donut Maze](https://adventofcode.com/2019/day/20) | ⭐⭐ | [day20.py](day20.py) | BFS con portali e livelli ricorsivi |
| 21 | [Springdroid Adventure](https://adventofcode.com/2019/day/21) | ⭐⭐ | [day21.py](day21.py) | programma springscript per il droide Intcode |
| 22 | [Slam Shuffle](https://adventofcode.com/2019/day/22) | ⭐⭐ | [day22.py](day22.py) | **funzioni lineari modulo n**, esponenziazione rapida e inverso modulare |
| 23 | [Category Six](https://adventofcode.com/2019/day/23) | ⭐⭐ | [day23.py](day23.py) | rete di 50 computer Intcode + NAT |
| 24 | [Planet of Discord](https://adventofcode.com/2019/day/24) | ⭐⭐ | [day24.py](day24.py) | automa cellulare, anche su griglie ricorsive |
| 25 | [Cryostasis](https://adventofcode.com/2019/day/25) | ⭐⭐ | [day25.py](day25.py) | avventura testuale Intcode risolta in automatico |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
