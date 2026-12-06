# 🎄 Advent of Code 2023

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2023  ❄
              /~o~*~\
             /*~*~o~*\        Produzione globale di neve ripartita!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2023.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Trebuchet?!](https://adventofcode.com/2023/day/1) | ⭐⭐ | [day01.py](day01.py) | parsing di cifre, anche scritte in lettere sovrapposte |
| 02 | [Cube Conundrum](https://adventofcode.com/2023/day/2) | ⭐⭐ | [day02.py](day02.py) | parsing + massimi per colore |
| 03 | [Gear Ratios](https://adventofcode.com/2023/day/3) | ⭐⭐ | [day03.py](day03.py) | griglia, adiacenze tra numeri e simboli |
| 04 | [Scratchcards](https://adventofcode.com/2023/day/4) | ⭐⭐ | [day04.py](day04.py) | insiemi + conteggio a cascata delle copie |
| 05 | [If You Give A Seed A Fertilizer](https://adventofcode.com/2023/day/5) | ⭐⭐ | [day05.py](day05.py) | mappatura di **intervalli** spezzati sui bordi delle regole |
| 06 | [Wait For It](https://adventofcode.com/2023/day/6) | ⭐⭐ | [day06.py](day06.py) | ricerca binaria sulla parabola (simmetria) |
| 07 | [Camel Cards](https://adventofcode.com/2023/day/7) | ⭐⭐ | [day07.py](day07.py) | ordinamento con chiave custom, jolly |
| 08 | [Haunted Wasteland](https://adventofcode.com/2023/day/8) | ⭐⭐ | [day08.py](day08.py) | cicli dei fantasmi + **mcm** (ipotesi verificata con assert) |
| 09 | [Mirage Maintenance](https://adventofcode.com/2023/day/9) | ⭐⭐ | [day09.py](day09.py) | differenze finite, estrapolazione avanti/indietro |
| 10 | [Pipe Maze](https://adventofcode.com/2023/day/10) | ⭐⭐ | [day10.py](day10.py) | anello di tubi + **shoelace e teorema di Pick** |
| 11 | [Cosmic Expansion](https://adventofcode.com/2023/day/11) | ⭐⭐ | [day11.py](day11.py) | distanze Manhattan con espansione pesata |
| 12 | [Hot Springs](https://adventofcode.com/2023/day/12) | ⭐⭐ | [day12.py](day12.py) | programmazione dinamica con memoizzazione |
| 13 | [Point of Incidence](https://adventofcode.com/2023/day/13) | ⭐⭐ | [day13.py](day13.py) | assi di simmetria con esattamente 1 differenza (smudge) |
| 14 | [Parabolic Reflector Dish](https://adventofcode.com/2023/day/14) | ⭐⭐ | [day14.py](day14.py) | **rilevamento di cicli** per 10⁹ iterazioni |
| 15 | [Lens Library](https://adventofcode.com/2023/day/15) | ⭐⭐ | [day15.py](day15.py) | hash + tabella hash ordinata |
| 16 | [The Floor Will Be Lava](https://adventofcode.com/2023/day/16) | ⭐⭐ | [day16.py](day16.py) | BFS dei raggi su (posizione, direzione) |
| 17 | [Clumsy Crucible](https://adventofcode.com/2023/day/17) | ⭐⭐ | [day17.py](day17.py) | **Dijkstra** con stato (posizione, direzione, passi) |
| 18 | [Lavaduct Lagoon](https://adventofcode.com/2023/day/18) | ⭐⭐ | [day18.py](day18.py) | **shoelace + Pick** su coordinate enormi |
| 19 | [Aplenty](https://adventofcode.com/2023/day/19) | ⭐⭐ | [day19.py](day19.py) | suddivisione di intervalli 4D nei workflow |
| 20 | [Pulse Propagation](https://adventofcode.com/2023/day/20) | ⭐⭐ | [day20.py](day20.py) | simulazione impulsi + periodi dei nodi → **mcm** |
| 21 | [Step Counter](https://adventofcode.com/2023/day/21) | ⭐⭐ | [day21.py](day21.py) | BFS su mappa infinita + **interpolazione quadratica** |
| 22 | [Sand Slabs](https://adventofcode.com/2023/day/22) | ⭐⭐ | [day22.py](day22.py) | caduta dei mattoni + grafo di appoggi |
| 23 | [A Long Walk](https://adventofcode.com/2023/day/23) | ⭐⭐ | [day23.py](day23.py) | compressione a grafo di incroci + DFS del cammino più lungo |
| 24 | [Never Tell Me The Odds](https://adventofcode.com/2023/day/24) | ⭐⭐ | [day24.py](day24.py) | geometria + **sistema lineare esatto** con `Fraction` |
| 25 | [Snowverload](https://adventofcode.com/2023/day/25) | ⭐⭐ | [day25.py](day25.py) | taglio minimo con **max-flow** (Edmonds-Karp) |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
