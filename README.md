# Four new extremal even unimodular lattices in dimension 48

**English** | [日本語](README.ja.md)

We give four even unimodular lattices of dimension $48$ with minimum norm $6$, i.e. extremal lattices:

| label | Gram matrix | certificate |
|---|---|---|
| 181-0 | [gram/181-0.txt](gram/181-0.txt) | [lattices/181-0.json](lattices/181-0.json) |
| 212-0 | [gram/212-0.txt](gram/212-0.txt) | [lattices/212-0.json](lattices/212-0.json) |
| 235-0 | [gram/235-0.txt](gram/235-0.txt) | [lattices/235-0.json](lattices/235-0.json) |
| 426-2 | [gram/426-2.txt](gram/426-2.txt) | [lattices/426-2.json](lattices/426-2.json) |

They are pairwise non-isometric. None of them is isometric to the previously known extremal lattices $P_{48p}$, $P_{48q}$, $P_{48n}$, $P_{48m}$, or to the lattice announced by [Kubischta and Teixeira](https://github.com/Eric-Kubischta/extremal-lattices) on 23 December 2026. We also reached the latter independently, by a different construction; see [below](#the-lattice-l_ast).

## Data

Each `gram/<label>.txt` is a $48 \times 48$ integer Gram matrix with respect to a lattice basis, one row per line, separated by spaces. Norms are squared lengths.

The files named `Lstar` belong to the lattice $L_\ast$ described below. Each `lattices/<label>.json` contains the same matrix under `Gram`. It also holds the data used by the verifier:

- two commuting isometries `s` and `r` of order $3$, as integer matrices acting on row vectors from the right ($x \mapsto xs$);
- the construction data `G`, `T`, `H`.

## Verification

Requires Python 3.10 or later and the standard library only.

```sh
python3 -B verify.py lattices/*.json
```

For each lattice the script checks that the Gram matrix agrees with `gram/<label>.txt`. It checks that the Gram matrix is symmetric, even, positive definite and of determinant $1$. It also checks that `s` and `r` are isometries generating a group $C_3 \times C_3$. Finally it proves that the minimum is $6$, using the gluing description below. It enumerates all $9{,}681{,}120$ candidate short configurations and finds that none of them has norm $2$ or $4$. The whole run takes about 10 seconds.

## Construction

Let $T$ be a fixed-point-free automorphism of order $3$ of $E_8$. Each lattice is obtained from $\sqrt{3}E_8^6$ by gluing over $\mathbb{F}_3$, then dividing by $\sqrt{3}$. The group $D = \langle s, r \rangle \cong C_3 \times C_3$ acts on each $E_8$ component by powers of $T$. The fixed lattices of the four subgroups of order $3$ in $D$ have ranks $16, 16, 8, 8$, and $D$ has no nonzero common fixed vector.

Fix these ranks. An exhaustive search over the gluing data ($931$ top-level representatives) gives exactly $37$ extremal gluings. Up to isometry, these are exactly the four lattices above. In particular, every extremal even unimodular lattice of dimension $48$ with such an action of $C_3 \times C_3$ is one of these four.

## The lattice $L_\ast$

The same method with fixed ranks $(0, 16, 16, 16)$ gives a further extremal lattice, $L_\ast$. Its data are in [gram/Lstar.txt](gram/Lstar.txt) and [lattices/Lstar.json](lattices/Lstar.json).

$L_\ast$ is isometric to the lattice L01-048 announced by Kubischta and Teixeira in [*Extremal lattices from quantum stabilizer codes*](https://github.com/Eric-Kubischta/extremal-lattices) (research announcement, 23 December 2026). The two constructions are different and were carried out independently. Theirs works modulo $2$, choosing an even unimodular lattice $L$ with $2L \subseteq M$ from a quantum stabilizer code in $M/2M$, where $M$ is an even unimodular lattice. Ours glues $\sqrt{3}E_8^6$ over $\mathbb{F}_3$.

An explicit isometry is given in [isometry/L01-048_to_Lstar.json](isometry/L01-048_to_Lstar.json): an integer matrix $P$ with $P G_\ast P^{\mathsf{T}} = G$, where $G_\ast$ and $G$ are the Gram matrices of $L_\ast$ and L01-048. To check it, download `grams/048/L01-048.txt` from their repository and run

```sh
python3 -B verify_isometry.py L01-048.txt
```

## License

Data (`gram/`, `lattices/`, `isometry/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code (`*.py`): [MIT](LICENSE).
