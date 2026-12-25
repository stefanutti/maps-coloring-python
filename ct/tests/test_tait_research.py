"""Checks of the statements of docs/proof/tait_merger_reversal-v1.md.

The research toolkit in experiments/tait_research is independent of the main
program.  These tests repeat, on random maps and on the stored examples, the
lemmas that the note proves by hand and the finite facts it reports.
"""
import json
import os
import random
import shutil
import subprocess
import sys

import pytest

CT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(CT, "experiments", "tait_research"))

from plane_cubic import from_faces, random_growth, theta  # noqa: E402
from ring import (all_type_words, classify_pentagon, is_type_a, outside_graph,  # noqa: E402
                  parse_ring_output, pentagon_ring, python_ring_classes, ring_closure,
                  ring_spec, ts_compatible)
from tait import (classify_merger, enumerate_tait, extend, is_good, is_tait,  # noqa: E402
                  kempe_class, kempe_cycle, kempe_cycles, switch)

EXAMPLES = os.path.join(CT, "examples", "planar")


def random_maps(count, seed, steps=(2, 9), min_face=None):
    rng = random.Random(seed)
    for _ in range(count):
        yield random_growth(theta(), rng.randint(*steps), rng)


def load_example(name):
    with open(os.path.join(EXAMPLES, name)) as fh:
        return from_faces(json.load(fh))


def edge_between(g, label, a, b):
    inv = {v: i for i, v in label.items()}
    return next(k for k in range(g.m) if set(g.ends(k)) == {inv[a], inv[b]})


def test_merger_stays_in_class_and_face_lengths():
    for g in random_maps(40, 1):
        faces, face_of = g.faces()
        for k in g.admissible_edges():
            g2, info = g.merge(k)
            g2.check_class()
            assert g2.n == g.n - 2
            f1 = len(faces[face_of[2 * k]])
            f2 = len(faces[face_of[2 * k + 1]])
            assert sorted(g2.face_lengths()).count(f1 + f2 - 4) >= 1


def test_parity_lemma_on_random_cuts():
    rng = random.Random(2)
    for g in random_maps(30, 3):
        for col in enumerate_tait(g, limit=5):
            for _ in range(10):
                s = {v for v in range(g.n) if rng.random() < 0.5}
                if not s or len(s) == g.n:
                    continue
                cut = [k for k in range(g.m) if (g.ends(k)[0] in s) != (g.ends(k)[1] in s)]
                for c in range(3):
                    assert sum(1 for k in cut if col[k] == c) % 2 == len(cut) % 2


def test_half_switch_extends_exactly_the_good_colourings():
    for g in random_maps(40, 4):
        for k in g.admissible_edges():
            g2, info = g.merge(k)
            for col in enumerate_tait(g2):
                good = is_good(g2, col, info["x"], info["y"])[0]
                new = extend(g, k, info, col)
                assert (new is not None) == good
                if new is not None:
                    assert is_tait(g, new)


def test_short_cut_forces_direct_reversal():
    seen = 0
    for g in random_maps(60, 5):
        for k in g.admissible_edges():
            g2, info = g.merge(k)
            if info["digon"]:
                continue
            kappa = g2.kappa(info["x"], info["y"])
            if kappa is not None and kappa <= 3:
                seen += 1
                for col in enumerate_tait(g2):
                    assert is_good(g2, col, info["x"], info["y"])[0]
    assert seen > 0


def test_face_of_length_at_most_four_needs_at_most_one_switch():
    seen = 0
    for g in random_maps(60, 6):
        faces, face_of = g.faces()
        for k in g.admissible_edges():
            if min(len(faces[face_of[2 * k]]), len(faces[face_of[2 * k + 1]])) > 4:
                continue
            g2, info = g.merge(k)
            x, y = info["x"], info["y"]
            for col in enumerate_tait(g2):
                if is_good(g2, col, x, y)[0]:
                    continue
                seen += 1
                # Lemma 6: switch the cycle through y of the colours of x and y
                cyc = kempe_cycle(g2, col, y, col[x], col[y])
                assert x not in cyc
                new = switch(col, cyc, col[x], col[y])
                assert is_good(g2, new, x, y)[0]
    assert seen > 0


def test_dead_merger_example():
    g, label = load_example("tait-dead-merger-20.planar")
    k = edge_between(g, label, 1, 2)
    res = classify_merger(g, k)
    assert (res["colourings"], res["classes"], res["good"]) == (6, 1, 0)
    # every colouring of G has the two ends of e on different complementary cycles
    u, v = g.ends(k)
    cols = enumerate_tait(g)
    assert len(cols) == 12
    for col in cols:
        a, b = [c for c in range(3) if c != col[k]]
        cyc_u = next(c for c in kempe_cycles(g, col, a, b) if any(u in g.ends(e) for e in c))
        assert all(v not in g.ends(e) for e in cyc_u)


def test_locked_diamond_example():
    g, label = load_example("tait-locked-diamond-30.planar")
    k = edge_between(g, label, 3, 4)
    faces, face_of = g.faces()
    assert sorted(len(faces[f]) for f in (face_of[2 * k], face_of[2 * k + 1], *g.end_faces(k))) == [5, 5, 5, 5]
    res = classify_merger(g, k)
    assert res["class_sizes"] == [6, 29] and res["locked_classes"] == 1
    g2, info = g.merge(k)
    locked = next(c for c in enumerate_tait(g2)
                  if not any(is_good(g2, d, info["x"], info["y"])[0] for d in kempe_class(g2, c)[0]))
    assert len(kempe_class(g2, locked)[0]) == 6


def test_pentagon_ring_words():
    words = ["".join(map(str, w)) for w in all_type_words()]
    assert len(words) == 60
    assert sum(is_type_a(w) for w in words) == 30
    for i in range(5):
        compatible = [w for w in words if ts_compatible(w, i)]
        assert len(compatible) == 24
        assert sum(is_type_a(w) for w in compatible) == 6


def test_one_pair_ring_argument_never_reaches_type_a():
    words = all_type_words()
    target = {w for w in words if is_type_a("".join(map(str, w)))}
    assert ring_closure(target, words) == target


@pytest.mark.skipif(shutil.which("cc") is None, reason="needs a C compiler")
def test_c_tool_agrees_with_python(tmp_path):
    tool = tmp_path / "kempe_classes"
    src = os.path.join(CT, "experiments", "tait_research", "kempe_classes.c")
    subprocess.run(["cc", "-O2", "-o", str(tool), src], check=True)
    specs, expected = [], []
    for g in random_maps(25, 7):
        for k in g.admissible_edges():
            g2, info = g.merge(k)
            lines = [f"{g2.n} {g2.m} 1"] + [f"{a} {b}" for a, b in (g2.ends(j) for j in range(g2.m))]
            lines.append(f"{info['x']} {-1 if info['digon'] else info['y']}")
            specs.append("\n".join(lines))
            expected.append(classify_merger(g, k))
    out = subprocess.run([str(tool)], input="\n".join(specs) + "\n", capture_output=True,
                         text=True, check=True).stdout.split("\n")
    pos = 0
    for exp in expected:
        ncol, ncls = map(int, out[pos].split())
        pos += 1
        sizes, good = [], 0
        for _ in range(ncls):
            s, gd = map(int, out[pos].split())
            pos += 1
            sizes.append(s)
            good += gd
        assert (ncol, sorted(sizes), good) == (exp["colourings"], exp["class_sizes"], exp["good"])
    # ring mode against the slow reference, on the locked diamond map
    g, _ = load_example("tait-locked-diamond-30.planar")
    faces, _ = g.faces()
    f = next(i for i, c in enumerate(faces) if len(c) == 5)
    n, edges, ring_ids = outside_graph(g, *pentagon_ring(g, f))
    out = subprocess.run([str(tool)], input=ring_spec(n, edges, ring_ids) + "\n",
                         capture_output=True, text=True, check=True).stdout.split("\n")
    (ncol, classes), _ = parse_ring_output(out, 0)
    assert (ncol, sorted((s, sorted(w)) for s, w in classes)) == python_ring_classes(n, edges, ring_ids)
    locked, _no_a = classify_pentagon(classes)
    assert locked == [0, 0, 0, 0, 0]
