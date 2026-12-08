"""Control cells against an independent map of decision #18 (SPEC-COMP-M4.13-CELLS 3, 4 and 7; T-M4.13-4
item 1, as a regression test).

The map here is built without the model's cell rule. It starts from the full core: the quarter mask of
the data file (``geometry.quarter_row_lengths``) is mirrored into four quadrants. Quarter node ``i`` sits on
full-core assembly column ``x = i``, and its mirror image sits on ``x = -1 - i``, so the core centre is the
assembly corner ``x = 0``.

Blades sit on the assembly corners ``(2a, 2b)``, so one blade is on the core centre. A blade's cell is
the four assemblies ``{2a - 1, 2a} x {2b - 1, 2b}``. The cell gets a blade only if all four of those
assemblies are fuel. Each quarter node is then mapped to the cell of its blade corner.

Decision #18 (log/decisions.md row 18) gives the counts that the map must reproduce:

====  ======  =============  ===============  ==========  =====================
core  cells   bladed cells   unbladed cells   rod groups  unrodded quarter nodes
====  ======  =============  ===============  ==========  =====================
240   22      17             5                10          11
560   44      39             5                22          11
764   62      52             10               29          14
====  ======  =============  ===============  ==========  =====================

The rod-group counts are those of CELLS 3 and NOTE-T-M4.13-6.

From ``2.0.0-dev.2``, the model must agree with this map on four things:

* the partition of the quarter nodes into cells (``cell``, up to the numbering of the cells);
* ``cell_bladed``;
* ``cell_group`` (-1 exactly on the unbladed cells; a group is a bladed cell and its diagonal mirror);
* ``rod_fraction``, which leaves every unbladed node at 0 in both rod modes.

The map itself must be octant symmetric, with a centre cell of 1 quarter node, plane cells of 2 and
interior cells of 4. Before ``2.0.0-dev.2`` (no ``cell_bladed``), the test skips.
"""
import json
import os

import numpy as np
import pytest

import toybwr

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
#: Decision #18 and CELLS 3: (cells, bladed cells, rod groups, unrodded quarter nodes) per core.
COUNTS = {240: (22, 17, 10, 11), 560: (44, 39, 22, 11), 764: (62, 52, 29, 14)}
SKIP = "the corrected control cells (cell_bladed) arrive at 2.0.0-dev.2 (SPEC-COMP-M4.13-CELLS 7)"


def _quarter_mask(n):
    """Quarter-core mask (rows x columns, bool) from the data file's ``geometry.quarter_row_lengths``,
    and the file's ``control_cell``."""
    with open(os.path.join(DATA_DIR, FILES[n])) as f:
        g = json.load(f)["geometry"]
    rows = g["quarter_row_lengths"]
    q = np.zeros((len(rows), max(rows)), bool)
    for i, L in enumerate(rows):
        q[i, :L] = True
    return q, g["control_cell"]


def independent_cells(qmask):
    """The decision #18 cells of a quarter mask, built from the full core (see the module docstring).

    Args:
        qmask: (rows, columns) bool quarter-core mask.

    Returns:
        dict {(i, j): ((a, b), bladed)} for every fuel node (i, j) of the quarter, where (a, b) is the
        node's blade corner (2a, 2b), and the number of bladed cells in the full core.
    """
    n = max(qmask.shape)

    def fuel(x, y):
        """True if full-core assembly (x, y) is fuel: its quarter image is in the mask."""
        i, j = (x if x >= 0 else -1 - x), (y if y >= 0 else -1 - y)
        return i < qmask.shape[0] and j < qmask.shape[1] and bool(qmask[i, j])

    def bladed(a, b):
        """True if the cell of blade corner (2a, 2b) has four fuel assemblies."""
        return all(fuel(x, y) for x in (2 * a - 1, 2 * a) for y in (2 * b - 1, 2 * b))

    out = {}
    for i, j in zip(*np.nonzero(qmask)):
        a, b = (int(i) + 1) // 2, (int(j) + 1) // 2        # the corner 2a with 2a - 1 <= i <= 2a
        assert 2 * a - 1 <= i <= 2 * a and 2 * b - 1 <= j <= 2 * b
        out[(int(i), int(j))] = ((a, b), bladed(a, b))
    full = sum(bladed(a, b) for a in range(-n, n + 1) for b in range(-n, n + 1))
    return out, full


@pytest.fixture(scope="module", params=sorted(FILES))
def core(request):
    """(core size, model, independent map, full-core bladed count, quarter mask)."""
    n = request.param
    m = toybwr.ToyBWR(os.path.join(DATA_DIR, FILES[n]))
    if not hasattr(m, "cell_bladed"):
        pytest.skip(SKIP)
    q, cs = _quarter_mask(n)
    assert cs == 2, "the independent map is for 2 x 2 control cells"
    cells, full = independent_cells(q)
    return n, m, cells, full, q


def test_independent_map_shape(core):
    """The independent map itself: the decision #18 counts; a centre cell of 1 quarter node, plane
    cells of 2 and interior cells of 4; octant symmetry of cells and blades. The full-core count of
    bladed cells matches the quarter (centre 1, each plane cell 2, each interior cell 4)."""
    n, _, cells, full, q = core
    by_cell = {}
    for node, (c, b) in cells.items():
        by_cell.setdefault(c, []).append(node)
        assert cells[(node[1], node[0])] == ((c[1], c[0]), b), ("octant", n, node)
    n_cells, n_bladed, _, n_unrodded = COUNTS[n]
    bl = {c: cells[nodes[0]][1] for c, nodes in by_cell.items()}
    assert len(by_cell) == n_cells
    assert sum(bl.values()) == n_bladed
    assert sum(not b for _, b in cells.values()) == n_unrodded
    for c, nodes in by_cell.items():
        assert len({cells[x][1] for x in nodes}) == 1, ("one flag per cell", n, c)
        if bl[c]:
            assert len(nodes) == {2: 1, 1: 2, 0: 4}[sum(v == 0 for v in c)], (n, c, nodes)
    assert by_cell[(0, 0)] == [(0, 0)] and bl[(0, 0)]
    weight = {c: 1 if c == (0, 0) else 2 if 0 in c else 4 for c in by_cell}
    assert full == sum(weight[c] for c in by_cell if bl[c]), (n, full)


def test_model_cells_equal_independent_map(core):
    """The model's ``cell`` gives the same partition of the quarter nodes as the independent map,
    ``cell_bladed`` the same blades, and ``n_cells``, ``n_groups`` and the unrodded nodes the counts of
    decision #18 (CELLS 3)."""
    n, m, cells, _, _ = core
    n_cells, n_bladed, n_groups, n_unrodded = COUNTS[n]
    nodes = [tuple(int(v) for v in p) for p in m.nodes]
    assert set(nodes) == set(cells), "the model's nodes are not the data file's quarter mask"
    blade = [cells[p][0] for p in nodes]
    ours = {c: k for k, c in enumerate(dict.fromkeys(blade))}
    pairs = set(zip(np.asarray(m.cell).tolist(), [ours[c] for c in blade]))
    assert len(pairs) == len(ours) == int(m.n_cells) == n_cells, "the partitions differ"
    bladed_node = np.array([cells[p][1] for p in nodes])
    cb = np.asarray(m.cell_bladed)
    assert cb.dtype == bool and cb.shape == (n_cells,)
    assert np.array_equal(cb[m.cell], bladed_node)
    assert int(cb.sum()) == n_bladed and int((~bladed_node).sum()) == n_unrodded
    assert int(m.n_groups) == n_groups


def test_groups_and_rod_fraction_leave_unbladed_cells_out(core):
    """``cell_group`` is -1 exactly on the unbladed cells. A rod group is a bladed cell and its mirror
    across the diagonal (two cells, or one on the diagonal). ``rod_fraction`` is 0 on every unbladed
    node, in both modes, even with every group fully inserted."""
    n, m, cells, _, _ = core
    cg, cb = np.asarray(m.cell_group), np.asarray(m.cell_bladed)
    assert np.array_equal(cg < 0, ~cb)
    nodes = [tuple(int(v) for v in p) for p in m.nodes]
    for g in range(int(m.n_groups)):
        corners = {cells[p][0] for p, c in zip(nodes, m.cell) if cg[c] == g}
        assert corners and corners == {(b, a) for a, b in corners}, (n, g, corners)
        assert len(corners) <= 2
    unrodded = ~cb[m.cell]
    saved = m.ctl["mode"]
    try:
        for mode in ("ceiling", "sequence"):
            m.ctl["mode"] = mode
            rank = np.arange(int(m.n_groups), dtype=float)[None]
            f = m.rod_fraction(np.array([float(m.n_groups) + 1.0]), rank)
            assert np.all(f[0, unrodded] == 0.0), (n, mode)
            assert np.all(f[0, ~unrodded] > 0.0), (n, mode, "a bladed node is not rodded at full insertion")
    finally:
        m.ctl["mode"] = saved
