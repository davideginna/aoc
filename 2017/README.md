# 🎄 Advent of Code 2017

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2017  ❄
              /~o~*~\
             /*~*~o~*\        La stampante di Babbo Natale riparata!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2017.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Inverse Captcha](https://adventofcode.com/2017/day/1) | ⭐⭐ | [day01.py](day01.py) | lista circolare |
| 02 | [Corruption Checksum](https://adventofcode.com/2017/day/2) | ⭐⭐ | [day02.py](day02.py) | checksum e divisibilità per riga |
| 03 | [Spiral Memory](https://adventofcode.com/2017/day/3) | ⭐⭐ | [day03.py](day03.py) | spirale: coordinate + somme dei vicini |
| 04 | [High-Entropy Passphrases](https://adventofcode.com/2017/day/4) | ⭐⭐ | [day04.py](day04.py) | passphrase con parole/anagrammi distinti |
| 05 | [A Maze of Twisty Trampolines, All Alike](https://adventofcode.com/2017/day/5) | ⭐⭐ | [day05.py](day05.py) | salti con offset variabili |
| 06 | [Memory Reallocation](https://adventofcode.com/2017/day/6) | ⭐⭐ | [day06.py](day06.py) | ridistribuzione + **rilevamento di cicli** |
| 07 | [Recursive Circus](https://adventofcode.com/2017/day/7) | ⭐⭐ | [day07.py](day07.py) | albero dei programmi + peso da correggere |
| 08 | [I Heard You Like Registers](https://adventofcode.com/2017/day/8) | ⭐⭐ | [day08.py](day08.py) | registri con istruzioni condizionali |
| 09 | [Stream Processing](https://adventofcode.com/2017/day/9) | ⭐⭐ | [day09.py](day09.py) | parser a stati dello stream |
| 10 | [Knot Hash](https://adventofcode.com/2017/day/10) | ⭐⭐ | [day10.py](day10.py) | **knot hash** |
| 11 | [Hex Ed](https://adventofcode.com/2017/day/11) | ⭐⭐ | [day11.py](day11.py) | coordinate esagonali |
| 12 | [Digital Plumber](https://adventofcode.com/2017/day/12) | ⭐⭐ | [day12.py](day12.py) | componenti connesse |
| 13 | [Packet Scanners](https://adventofcode.com/2017/day/13) | ⭐⭐ | [day13.py](day13.py) | scanner periodici + ritardo minimo |
| 14 | [Disk Defragmentation](https://adventofcode.com/2017/day/14) | ⭐⭐ | [day14.py](day14.py) | griglia dal knot hash + regioni connesse |
| 15 | [Dueling Generators](https://adventofcode.com/2017/day/15) | ⭐⭐ | [day15.py](day15.py) | generatori congruenziali |
| 16 | [Permutation Promenade](https://adventofcode.com/2017/day/16) | ⭐⭐ | [day16.py](day16.py) | danza + **rilevamento del ciclo** per 10⁹ ripetizioni |
| 17 | [Spinlock](https://adventofcode.com/2017/day/17) | ⭐⭐ | [day17.py](day17.py) | spinlock; parte 2 tiene solo la posizione 1 |
| 18 | [Duet](https://adventofcode.com/2017/day/18) | ⭐⭐ | [day18.py](day18.py) | interprete duet + due programmi con code |
| 19 | [A Series of Tubes](https://adventofcode.com/2017/day/19) | ⭐⭐ | [day19.py](day19.py) | percorso nella griglia |
| 20 | [Particle Swarm](https://adventofcode.com/2017/day/20) | ⭐⭐ | [day20.py](day20.py) | particelle: lungo periodo + collisioni |
| 21 | [Fractal Art](https://adventofcode.com/2017/day/21) | ⭐⭐ | [day21.py](day21.py) | frattale con regole su blocchi ruotati/specchiati |
| 22 | [Sporifica Virus](https://adventofcode.com/2017/day/22) | ⭐⭐ | [day22.py](day22.py) | virus su griglia infinita |
| 23 | [Coprocessor Conflagration](https://adventofcode.com/2017/day/23) | ⭐⭐ | [day23.py](day23.py) | **analisi del programma**: conteggio dei non primi |
| 24 | [Electromagnetic Moat](https://adventofcode.com/2017/day/24) | ⭐⭐ | [day24.py](day24.py) | DFS dei ponti di componenti |
| 25 | [The Halting Problem](https://adventofcode.com/2017/day/25) | ⭐⭐ | [day25.py](day25.py) | macchina di Turing letta dal testo |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
