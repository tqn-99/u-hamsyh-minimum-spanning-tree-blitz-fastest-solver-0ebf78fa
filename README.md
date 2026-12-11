# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/tqn-99/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/tqn-99/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Kompetisi: [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — $2, 10 dibayar. Deadline: 16 Des 2026 08:00 WIB.

## Entry

`main.py` (504 byte, Python 3.13, stdlib saja): baca graf dari `/input/<id>.in`, tulis bobot total MST eksak (atau -1 bila tak terhubung) ke `/output/<id>.out`. Kruskal dengan union-find (path halving + union by size), integer eksak (bobot sampai 2^62-1, total melewati 2^63).

Keputusan kecepatan: parsing `map(int, ...)` level-C; sisi diurutkan lewat indeks (`sorted(range(m), key=ws.__getitem__)`, stabil) agar sort 100.000 sisi ~2x lebih cepat daripada sort tuple — diukur in-process 0,118 dtk vs 0,154 dtk untuk pipeline yang sama pada graf 50.000 titik / 100.000 sisi. Loop union-find inline tanpa pemanggilan fungsi; berhenti begitu `n-1` sisi diterima.

## Verifikasi

- 7 contoh publik kit cocok byte-per-byte (ex1-brief s.d. ex6-no-edges + p1-practice 17.600 titik / 50.600 sisi).
- 177 kasus fuzz (loop, sisi ganda, bobot 0, bobot 2^62-1, graf tak terhubung, rantai, bintang) cocok dengan Prim independen berbasis heap: 0 gagal.
- Benchmark lokal (Python 3.12, wall termasuk startup ~30 mdtk): dense 390 titik / 77.865 sisi ~0,15 dtk; sparse 50.000 titik / 100.000 sisi ~0,31 dtk; rantai 49.800 titik ~0,18 dtk; bintang 39.600 titik ~0,16 dtk; tak terhubung ~0,15 dtk. Batas hidden 1,05–1,28 dtk.
