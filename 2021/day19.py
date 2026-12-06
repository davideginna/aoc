"""2021 Day 19: Beacon Scanner - ricostruzione della mappa dei beacon da scanner con orientamento ignoto.

Idea:
- Ogni scanner può avere uno dei 24 orientamenti (rotazioni del cubo).
- Due scanner si sovrappongono se condividono almeno 12 beacon. Per evitare di provare
  tutte le rotazioni su tutte le coppie, si usa un'impronta indipendente da rotazione e
  traslazione: l'insieme delle distanze al quadrato tra coppie di beacon. 12 beacon comuni
  danno almeno 66 (= 12*11/2) distanze in comune; solo in quel caso si cerca l'allineamento.
- Si parte dallo scanner 0 (sistema di riferimento) e si allineano gli altri a catena
  (visita in ampiezza), confrontandoli con gli scanner già posizionati.
"""
from collections import Counter
from itertools import combinations, permutations, product

from aoc import read_input

MIN_COMMON_BEACONS = 12
MIN_COMMON_DISTANCES = MIN_COMMON_BEACONS * (MIN_COMMON_BEACONS - 1) // 2

EXAMPLE = """--- scanner 0 ---
404,-588,-901
528,-643,409
-838,591,734
390,-675,-793
-537,-823,-458
-485,-357,347
-345,-311,381
-661,-816,-575
-876,649,763
-618,-824,-621
553,345,-567
474,580,667
-447,-329,318
-584,868,-557
544,-627,-890
564,392,-477
455,729,728
-892,524,684
-689,845,-530
423,-701,434
7,-33,-71
630,319,-379
443,580,662
-789,900,-551
459,-707,401

--- scanner 1 ---
686,422,578
605,423,415
515,917,-361
-336,658,858
95,138,22
-476,619,847
-340,-569,-846
567,-361,727
-460,603,-452
669,-402,600
729,430,532
-500,-761,534
-322,571,750
-466,-666,-811
-429,-592,574
-355,545,-477
703,-491,-529
-328,-685,520
413,935,-424
-391,539,-444
586,-435,557
-364,-763,-893
807,-499,-711
755,-354,-619
553,889,-390

--- scanner 2 ---
649,640,665
682,-795,504
-784,533,-524
-644,584,-595
-588,-843,648
-30,6,44
-674,560,763
500,723,-460
609,671,-379
-555,-800,653
-675,-892,-343
697,-426,-610
578,704,681
493,664,-388
-671,-858,530
-667,343,800
571,-461,-707
-138,-166,112
-889,563,-600
646,-828,498
640,759,510
-630,509,768
-681,-892,-333
673,-379,-804
-742,-814,-386
577,-820,562

--- scanner 3 ---
-589,542,597
605,-692,669
-500,565,-823
-660,373,557
-458,-679,-417
-488,449,543
-626,468,-788
338,-750,-386
528,-832,-391
562,-778,733
-938,-730,414
543,643,-506
-524,371,-870
407,773,750
-104,29,83
378,-903,-323
-778,-728,485
426,699,580
-438,-605,-362
-469,-447,-387
509,732,623
647,635,-688
-868,-804,481
614,-800,639
595,780,-596

--- scanner 4 ---
727,592,562
-293,-554,779
441,611,-461
-714,465,-776
-743,427,-804
-660,-479,-426
832,-632,460
927,-485,-438
408,393,-506
466,436,-512
110,16,151
-258,-428,682
-393,719,612
-211,-452,876
808,-476,-593
-575,615,604
-485,667,467
-680,325,-822
-627,-443,-432
872,-547,-609
833,512,582
807,604,487
839,-516,451
891,-625,532
-652,-548,-490
30,-46,-14
"""


def parse(text):
    scanners = []
    for block in text.strip().split("\n\n"):
        lines = block.splitlines()[1:]  # salta l'intestazione "--- scanner N ---"
        scanners.append([tuple(map(int, line.split(","))) for line in lines])
    return scanners


def determinant(matrix):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def all_rotations():
    """Le 24 matrici di rotazione: permutazioni degli assi con segni, a determinante +1."""
    rotations = []
    for axes in permutations(range(3)):
        for signs in product((1, -1), repeat=3):
            matrix = [[0, 0, 0] for _ in range(3)]
            for row, (axis, sign) in enumerate(zip(axes, signs)):
                matrix[row][axis] = sign
            if determinant(matrix) == 1:
                rotations.append(matrix)
    return rotations


ROTATIONS = all_rotations()


def rotate(point, matrix):
    return tuple(sum(m * p for m, p in zip(row, point)) for row in matrix)


def distance_fingerprint(beacons):
    """Distanze al quadrato tra tutte le coppie di beacon (invarianti per rotazione e traslazione)."""
    return Counter(
        sum((a - b) ** 2 for a, b in zip(p, q)) for p, q in combinations(beacons, 2)
    )


def common_distances(fingerprint_a, fingerprint_b):
    return sum((fingerprint_a & fingerprint_b).values())


def align(known_beacons, beacons):
    """Cerca rotazione e traslazione che portano almeno 12 beacon di `beacons` su `known_beacons`.

    Restituisce (beacon trasformati, posizione dello scanner) oppure None.
    """
    known = set(known_beacons)
    for matrix in ROTATIONS:
        rotated = [rotate(b, matrix) for b in beacons]
        offsets = Counter(
            tuple(k - r for k, r in zip(known_point, rotated_point))
            for known_point in known_beacons
            for rotated_point in rotated
        )
        offset, count = offsets.most_common(1)[0]
        if count >= MIN_COMMON_BEACONS:
            moved = [tuple(r + o for r, o in zip(point, offset)) for point in rotated]
            assert len(known & set(moved)) >= MIN_COMMON_BEACONS
            return moved, offset
    return None


def locate_scanners(scanners):
    """Restituisce (beacon nel sistema dello scanner 0, posizioni degli scanner)."""
    fingerprints = [distance_fingerprint(beacons) for beacons in scanners]
    placed = {0: scanners[0]}          # indice -> beacon già in coordinate assolute
    positions = {0: (0, 0, 0)}
    to_visit = [0]
    while to_visit:
        reference = to_visit.pop()
        for index, beacons in enumerate(scanners):
            if index in placed:
                continue
            if common_distances(fingerprints[reference], fingerprints[index]) < MIN_COMMON_DISTANCES:
                continue
            result = align(placed[reference], beacons)
            if result is not None:
                placed[index], positions[index] = result
                to_visit.append(index)
    assert len(placed) == len(scanners), "alcuni scanner non sono collegati"
    all_beacons = {b for beacons in placed.values() for b in beacons}
    return all_beacons, list(positions.values())


def part1(scanners):
    beacons, _ = locate_scanners(scanners)
    return len(beacons)


def part2(scanners):
    _, positions = locate_scanners(scanners)
    return max(sum(abs(a - b) for a, b in zip(p, q)) for p, q in combinations(positions, 2))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 79
    assert part2(parse(EXAMPLE)) == 3621
    data = parse(read_input(19, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
