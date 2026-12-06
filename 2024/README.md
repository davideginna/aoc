# 🎄 Advent of Code 2024

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2024  ❄
              /~o~*~\
             /*~*~o~*\        Lo Storico Capo è stato ritrovato!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2024.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Historian Hysteria](https://adventofcode.com/2024/day/1) | ⭐⭐ | [day01.py](day01.py) | ordinamento + `Counter` |
| 02 | [Red-Nosed Reports](https://adventofcode.com/2024/day/2) | ⭐⭐ | [day02.py](day02.py) | controllo monotonia, rimozione di un livello |
| 03 | [Mull It Over](https://adventofcode.com/2024/day/3) | ⭐⭐ | [day03.py](day03.py) | regex con stato do/don't |
| 04 | [Ceres Search](https://adventofcode.com/2024/day/4) | ⭐⭐ | [day04.py](day04.py) | ricerca in 8 direzioni + pattern a X |
| 05 | [Print Queue](https://adventofcode.com/2024/day/5) | ⭐⭐ | [day05.py](day05.py) | ordinamento con comparatore dalle regole |
| 06 | [Guard Gallivant](https://adventofcode.com/2024/day/6) | ⭐⭐ | [day06.py](day06.py) | simulazione + rilevamento di cicli con ostacolo |
| 07 | [Bridge Repair](https://adventofcode.com/2024/day/7) | ⭐⭐ | [day07.py](day07.py) | ricorsione sugli operatori (`+`, `*`, concatenazione) |
| 08 | [Resonant Collinearity](https://adventofcode.com/2024/day/8) | ⭐⭐ | [day08.py](day08.py) | antinodi su rette discrete (passo diviso per MCD) |
| 09 | [Disk Fragmenter](https://adventofcode.com/2024/day/9) | ⭐⭐ | [day09.py](day09.py) | compattazione del disco a blocchi e a file |
| 10 | [Hoof It](https://adventofcode.com/2024/day/10) | ⭐⭐ | [day10.py](day10.py) | ricerca dei sentieri in salita (DFS) |
| 11 | [Plutonian Pebbles](https://adventofcode.com/2024/day/11) | ⭐⭐ | [day11.py](day11.py) | conteggio per valore invece che lista (75 battiti) |
| 12 | [Garden Groups](https://adventofcode.com/2024/day/12) | ⭐⭐ | [day12.py](day12.py) | flood fill, perimetro e conteggio dei lati |
| 13 | [Claw Contraption](https://adventofcode.com/2024/day/13) | ⭐⭐ | [day13.py](day13.py) | **regola di Cramer** su sistemi 2x2 |
| 14 | [Restroom Redoubt](https://adventofcode.com/2024/day/14) | ⭐⭐ | [day14.py](day14.py) | moto su toro, albero = nessuna sovrapposizione |
| 15 | [Warehouse Woes](https://adventofcode.com/2024/day/15) | ⭐⭐ | [day15.py](day15.py) | spinta di casse, anche larghe (BFS del blocco) |
| 16 | [Reindeer Maze](https://adventofcode.com/2024/day/16) | ⭐⭐ | [day16.py](day16.py) | **Dijkstra** con costo di rotazione + celle sui cammini ottimi |
| 17 | [Chronospatial Computer](https://adventofcode.com/2024/day/17) | ⭐⭐ | [day17.py](day17.py) | interprete 3 bit + **ricostruzione di A a ritroso** |
| 18 | [RAM Run](https://adventofcode.com/2024/day/18) | ⭐⭐ | [day18.py](day18.py) | BFS + ricerca binaria del primo byte bloccante |
| 19 | [Linen Layout](https://adventofcode.com/2024/day/19) | ⭐⭐ | [day19.py](day19.py) | DP sul numero di composizioni |
| 20 | [Race Condition](https://adventofcode.com/2024/day/20) | ⭐⭐ | [day20.py](day20.py) | distanze dal percorso unico, scorciatoie entro raggio Manhattan |
| 21 | [Keypad Conundrum](https://adventofcode.com/2024/day/21) | ⭐⭐ | [day21.py](day21.py) | DP ricorsiva su catene di tastiere (25 robot) |
| 22 | [Monkey Market](https://adventofcode.com/2024/day/22) | ⭐⭐ | [day22.py](day22.py) | PRNG + somma per sequenza di 4 variazioni |
| 23 | [LAN Party](https://adventofcode.com/2024/day/23) | ⭐⭐ | [day23.py](day23.py) | triangoli + **clique massima** (Bron-Kerbosch) |
| 24 | [Crossed Wires](https://adventofcode.com/2024/day/24) | ⭐⭐ | [day24.py](day24.py) | simulazione + **analisi strutturale del sommatore** ripple-carry |
| 25 | [Code Chronicle](https://adventofcode.com/2024/day/25) | ⭐⭐ | [day25.py](day25.py) | confronto altezze serrature/chiavi |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
