# 🎄 Advent of Code 2015

```
                 ★
                /o\
               /*~*\          ❄  Advent of Code 2015  ❄
              /~o~*~\
             /*~*~o~*\        Il meteo di Babbo Natale è sistemato!
            /~o~*~*~o~\       50/50 ★
           /*~*~o~*~*~*\
          /~o~*~*~o~*~o~\
                |||
          ~~~~~~~~~~~~~~~~~
```

Soluzioni in Python 3 (solo libreria standard). Dalla radice del repository:

```bash
python3 -m 2015.day01
```

| Giorno | Puzzle | Stelle | Soluzione | Tecnica |
|:---:|---|:---:|:---:|---|
| 01 | [Not Quite Lisp](https://adventofcode.com/2015/day/1) | ⭐⭐ | [day01.py](day01.py) | contatore + prima posizione nel seminterrato |
| 02 | [I Was Told There Would Be No Math](https://adventofcode.com/2015/day/2) | ⭐⭐ | [day02.py](day02.py) | area e nastro per scatola |
| 03 | [Perfectly Spherical Houses in a Vacuum](https://adventofcode.com/2015/day/3) | ⭐⭐ | [day03.py](day03.py) | insiemi di case, Babbo e Robo-Babbo |
| 04 | [The Ideal Stocking Stuffer](https://adventofcode.com/2015/day/4) | ⭐⭐ | [day04.py](day04.py) | **MD5** con `hashlib` |
| 05 | [Doesn't He Have Intern-Elves For This?](https://adventofcode.com/2015/day/5) | ⭐⭐ | [day05.py](day05.py) | regole testuali su coppie e ripetizioni |
| 06 | [Probably a Fire Hazard](https://adventofcode.com/2015/day/6) | ⭐⭐ | [day06.py](day06.py) | griglia 1000x1000 di luci |
| 07 | [Some Assembly Required](https://adventofcode.com/2015/day/7) | ⭐⭐ | [day07.py](day07.py) | circuito di porte con **memoizzazione** |
| 08 | [Matchsticks](https://adventofcode.com/2015/day/8) | ⭐⭐ | [day08.py](day08.py) | escape dei letterali (`ast.literal_eval`) |
| 09 | [All in a Single Night](https://adventofcode.com/2015/day/9) | ⭐⭐ | [day09.py](day09.py) | permutazioni delle città (TSP piccolo) |
| 10 | [Elves Look, Elves Say](https://adventofcode.com/2015/day/10) | ⭐⭐ | [day10.py](day10.py) | look-and-say per gruppi |
| 11 | [Corporate Policy](https://adventofcode.com/2015/day/11) | ⭐⭐ | [day11.py](day11.py) | incremento in base 26 + regole |
| 12 | [JSAbacusFramework.io](https://adventofcode.com/2015/day/12) | ⭐⭐ | [day12.py](day12.py) | visita ricorsiva del JSON, ignorando "red" |
| 13 | [Knights of the Dinner Table](https://adventofcode.com/2015/day/13) | ⭐⭐ | [day13.py](day13.py) | permutazioni attorno al tavolo |
| 14 | [Reindeer Olympics](https://adventofcode.com/2015/day/14) | ⭐⭐ | [day14.py](day14.py) | simulazione secondo per secondo della gara |
| 15 | [Science for Hungry People](https://adventofcode.com/2015/day/15) | ⭐⭐ | [day15.py](day15.py) | ricerca sulle ripartizioni dei 100 cucchiaini |
| 16 | [Aunt Sue](https://adventofcode.com/2015/day/16) | ⭐⭐ | [day16.py](day16.py) | filtri sulle proprietà delle zie |
| 17 | [No Such Thing as Too Much](https://adventofcode.com/2015/day/17) | ⭐⭐ | [day17.py](day17.py) | combinazioni di contenitori |
| 18 | [Like a GIF For Your Yard](https://adventofcode.com/2015/day/18) | ⭐⭐ | [day18.py](day18.py) | vita di Conway con angoli fissi |
| 19 | [Medicine for Rudolph](https://adventofcode.com/2015/day/19) | ⭐⭐ | [day19.py](day19.py) | sostituzioni + **struttura della grammatica** per la parte 2 |
| 20 | [Infinite Elves and Infinite Houses](https://adventofcode.com/2015/day/20) | ⭐⭐ | [day20.py](day20.py) | setaccio sui divisori |
| 21 | [RPG Simulator 20XX](https://adventofcode.com/2015/day/21) | ⭐⭐ | [day21.py](day21.py) | tutte le combinazioni di equipaggiamento |
| 22 | [Wizard Simulator 20XX](https://adventofcode.com/2015/day/22) | ⭐⭐ | [day22.py](day22.py) | **Dijkstra** sugli stati del duello di magie |
| 23 | [Opening the Turing Lock](https://adventofcode.com/2015/day/23) | ⭐⭐ | [day23.py](day23.py) | interprete a due registri |
| 24 | [It Hangs in the Balance](https://adventofcode.com/2015/day/24) | ⭐⭐ | [day24.py](day24.py) | gruppi di peso uguale dal più piccolo, prodotto minimo |
| 25 | [Let It Snow](https://adventofcode.com/2015/day/25) | ⭐⭐ | [day25.py](day25.py) | **esponenziazione modulare** per la posizione in diagonale |

**Totale: 50/50 ⭐**

> L'ultimo giorno ha una sola parte: la seconda stella si ottiene completando tutti gli altri.
