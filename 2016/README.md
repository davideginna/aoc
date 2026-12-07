# 🎄 Advent of Code 2016

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2016  ❄
              /~o~*~\
             /*~*~o~*\        Il piano di Easter Bunny è sventato!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2016.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [No Time for a Taxicab](https://adventofcode.com/2016/day/1) | ⭐⭐ | [day01.py](day01.py) | svolte su griglia + primo punto rivisitato |
| 02 | [Bathroom Security](https://adventofcode.com/2016/day/2) | ⭐⭐ | [day02.py](day02.py) | tastierini come mappe di posizioni |
| 03 | [Squares With Three Sides](https://adventofcode.com/2016/day/3) | ⭐⭐ | [day03.py](day03.py) | triangoli per righe e per colonne |
| 04 | [Security Through Obscurity](https://adventofcode.com/2016/day/4) | ⭐⭐ | [day04.py](day04.py) | checksum + cifrario di Cesare |
| 05 | [How About a Nice Game of Chess?](https://adventofcode.com/2016/day/5) | ⭐⭐ | [day05.py](day05.py) | **MD5** con `hashlib` |
| 06 | [Signals and Noise](https://adventofcode.com/2016/day/6) | ⭐⭐ | [day06.py](day06.py) | frequenze per colonna |
| 07 | [Internet Protocol Version 7](https://adventofcode.com/2016/day/7) | ⭐⭐ | [day07.py](day07.py) | ABBA/ABA dentro e fuori le parentesi |
| 08 | [Two-Factor Authentication](https://adventofcode.com/2016/day/8) | ⭐⭐ | [day08.py](day08.py) | schermo con rotazioni + **lettura automatica delle lettere** |
| 09 | [Explosives in Cyberspace](https://adventofcode.com/2016/day/9) | ⭐⭐ | [day09.py](day09.py) | decompressione ricorsiva contando le lunghezze |
| 10 | [Balance Bots](https://adventofcode.com/2016/day/10) | ⭐⭐ | [day10.py](day10.py) | simulazione dei robot con i microchip |
| 11 | [Radioisotope Thermoelectric Generators](https://adventofcode.com/2016/day/11) | ⭐⭐ | [day11.py](day11.py) | **BFS** sugli stati dei piani (coppie equivalenti) |
| 12 | [Leonardo's Monorail](https://adventofcode.com/2016/day/12) | ⭐⭐ | [day12.py](day12.py) | interprete **assembunny** condiviso |
| 13 | [A Maze of Twisty Little Cubicles](https://adventofcode.com/2016/day/13) | ⭐⭐ | [day13.py](day13.py) | BFS su labirinto generato da formula |
| 14 | [One-Time Pad](https://adventofcode.com/2016/day/14) | ⭐⭐ | [day14.py](day14.py) | MD5 con **key stretching** e cache |
| 15 | [Timing is Everything](https://adventofcode.com/2016/day/15) | ⭐⭐ | [day15.py](day15.py) | allineamento dei dischi (congruenze) |
| 16 | [Dragon Checksum](https://adventofcode.com/2016/day/16) | ⭐⭐ | [day16.py](day16.py) | curva del drago + checksum |
| 17 | [Two Steps Forward](https://adventofcode.com/2016/day/17) | ⭐⭐ | [day17.py](day17.py) | BFS con porte decise dall'MD5 |
| 18 | [Like a Rogue](https://adventofcode.com/2016/day/18) | ⭐⭐ | [day18.py](day18.py) | righe di trappole generate dalla precedente |
| 19 | [An Elephant Named Joseph](https://adventofcode.com/2016/day/19) | ⭐⭐ | [day19.py](day19.py) | **Giuseppe Flavio** (anche con il vicino di fronte) |
| 20 | [Firewall Rules](https://adventofcode.com/2016/day/20) | ⭐⭐ | [day20.py](day20.py) | fusione di intervalli di IP |
| 21 | [Scrambled Letters and Hash](https://adventofcode.com/2016/day/21) | ⭐⭐ | [day21.py](day21.py) | permutazioni e loro inverse |
| 22 | [Grid Computing](https://adventofcode.com/2016/day/22) | ⭐⭐ | [day22.py](day22.py) | coppie di nodi + **analisi della griglia** |
| 23 | [Safe Cracking](https://adventofcode.com/2016/day/23) | ⭐⭐ | [day23.py](day23.py) | assembunny con `tgl` + ottimizzazione della moltiplicazione |
| 24 | [Air Duct Spelunking](https://adventofcode.com/2016/day/24) | ⭐⭐ | [day24.py](day24.py) | BFS tra i punti + permutazioni |
| 25 | [Clock Signal](https://adventofcode.com/2016/day/25) | ⭐⭐ | [day25.py](day25.py) | assembunny: cerca il segnale 0,1,0,1… |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
