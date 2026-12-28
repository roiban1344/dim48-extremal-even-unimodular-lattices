# Four new extremal even unimodular lattices in dimension 48

**roiban1344** · December 2026 · [Announcement (PDF)](note/note.pdf) · [TeX](note/note.tex) · [日本語](README.ja.md)

We construct four pairwise non-isometric even unimodular lattices of dimension 48 and minimum norm 6. They are distinct from $P_{48p}, P_{48q}, P_{48n}, P_{48m}$ and from L01-048, announced by [Kubischta and Teixeira](https://github.com/Eric-Kubischta/extremal-lattices) on 23 December 2026. This brings the number of known extremal classes to **at least nine**.

| label | Gram matrix | certificate |
|---|---|---|
| 181-0 | [gram/181-0.txt](gram/181-0.txt) | [lattices/181-0.json](lattices/181-0.json) |
| 212-0 | [gram/212-0.txt](gram/212-0.txt) | [lattices/212-0.json](lattices/212-0.json) |
| 235-0 | [gram/235-0.txt](gram/235-0.txt) | [lattices/235-0.json](lattices/235-0.json) |
| 426-2 | [gram/426-2.txt](gram/426-2.txt) | [lattices/426-2.json](lattices/426-2.json) |

## Construction and classification

These four classes exhaust the extremal even unimodular lattices in dimension 48 admitting a group $D\cong C_3\times C_3$ of isometries whose four subgroups of order 3 have fixed lattices of ranks $16,16,8,8$.

For $W=E_8$, take the inverse image in $W^6$ of a 24-dimensional self-orthogonal subspace of $(W/3W)^6$ and scale by $1/\sqrt{3}$. In the certificates, `G` is the Gram matrix of $W$ and the rows of `H` form a basis of the inverse image. Thus $H G^{\oplus 6} H^{\mathsf T}=3\,\mathrm{Gram}$. The matrices `s` and `r` generate $D$ and act on rows from the right. See [§§2–3 of the announcement](note/note.pdf) for `T`, `S`, `B0`, `B1`, `B2`, `Xi` and the comparison of classes.

## Verification

Run from the repository root with Python 3.10 or later. Only the standard library is required.

```sh
python3 -B verify.py lattices/*.json
```

For the four new lattices and $L_\ast$ below, the script checks that `Gram` agrees with the space-separated matrix in `gram/` and verifies symmetry, evenness, positive definiteness, determinant 1, the glue equations, the group action and minimum norm 6. Norms are squared lengths. The five checks take about 10 seconds in total.

For each lattice the script treats the zero $z$-projection separately. For nonzero projections it checks $6080\cdot3^6+480\cdot5\cdot27\cdot3^4=9{,}681{,}120$ candidate tuples by matching partial sums. The two terms correspond to six and five nonzero components of the projection, respectively. Each line should report `collisions=0`. For the four new examples, `rho` gives the invariant of $(L,D)$ in §3. The classification search and Sylow normalizer computations are separate.

## Independent construction of L01-048

With fixed ranks $0,16,16,16$ we independently obtained [$L_\ast$](gram/Lstar.txt) ([certificate](lattices/Lstar.json)). It represents the same class as L01-048. The [integer matrix](isometry/L01-048_to_Lstar.json) $P$ satisfies $P G_\ast P^{\mathsf T}=G_{\text{L01-048}}$.

Save [L01-048.txt](https://github.com/Eric-Kubischta/extremal-lattices/blob/32369f682dc94d6809a69937732731e6f340f507/grams/048/L01-048.txt) using **Download raw file**, preserving the line endings. The script checks the file's SHA-256 before verifying the isometry.

```sh
python3 -B verify_isometry.py L01-048.txt
```

## License

Data (`gram/`, `lattices/`, `isometry/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code (`*.py`): [MIT](LICENSE).
