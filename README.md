# Four new extremal even unimodular lattices in dimension 48

*Research announcement, December 2026.*

We give four even unimodular lattices of dimension 48 with minimum norm 6, i.e. extremal lattices:

| label | Gram matrix | certificate |
|---|---|---|
| 181-0 | [gram/181-0.txt](gram/181-0.txt) | [lattices/181-0.json](lattices/181-0.json) |
| 212-0 | [gram/212-0.txt](gram/212-0.txt) | [lattices/212-0.json](lattices/212-0.json) |
| 235-0 | [gram/235-0.txt](gram/235-0.txt) | [lattices/235-0.json](lattices/235-0.json) |
| 426-2 | [gram/426-2.txt](gram/426-2.txt) | [lattices/426-2.json](lattices/426-2.json) |

They are pairwise non-isometric. None of them is isometric to the previously known extremal lattices P48p, P48q, P48n, P48m, or to the lattice announced by [Kubischta and Teixeira](https://github.com/Eric-Kubischta/extremal-lattices) on 23 December 2026.

## Data

Each `gram/<label>.txt` is a 48 × 48 integer Gram matrix with respect to a lattice basis, one row per line, separated by spaces. Norms are squared lengths.

Each `lattices/<label>.json` contains the same matrix under `Gram`. It also holds the data used by the verifier:

- two commuting isometries `s` and `r` of order 3, as integer matrices acting on row vectors from the right (x ↦ xs);
- the construction data `G`, `T`, `H`.

## Verification

Requires Python 3.10 or later and the standard library only.

```sh
python3 -B verify.py lattices/*.json
```

For each lattice the script checks that the Gram matrix agrees with `gram/<label>.txt`. It checks that the Gram matrix is symmetric, even, positive definite and of determinant 1. It also checks that `s` and `r` are isometries generating a group C3 × C3. Finally it proves that the minimum is 6, using the gluing description below. It enumerates all 9,681,120 candidate short configurations and finds that none of them has norm 2 or 4. The whole run takes about 8 seconds.

## Construction

Let T be a fixed-point-free automorphism of order 3 of E8. Each lattice is obtained from √3·E8⁶ by gluing over F3, then dividing by √3. The group D = ⟨s, r⟩ ≅ C3 × C3 acts on each E8 component by powers of T. The fixed lattices of the four subgroups of order 3 in D have ranks 16, 16, 8 and 8, and D has no nonzero common fixed vector.

Fix these ranks. An exhaustive search over the gluing data (931 top-level representatives) gives exactly 37 extremal gluings. Up to isometry, these are exactly the four lattices above. In particular, every extremal even unimodular lattice of dimension 48 with such an action of C3 × C3 is one of these four.

## License

Data (`gram/`, `lattices/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code (`verify.py`): [MIT](LICENSE).
