# 48次元極値偶ユニモジュラー格子の新たな4等長類

**roiban1344** · 2026年12月 · [速報（PDF）](note/note.ja.pdf) · [TeX](note/note.ja.tex) · [English](README.md)

最小ノルム6の48次元偶ユニモジュラー格子を新たに4つ構成しました。これらは互いに等長でなく、従来の $P_{48p}, P_{48q}, P_{48n}, P_{48m}$ および [Kubischta と Teixeira](https://github.com/Eric-Kubischta/extremal-lattices) が2026年12月23日に発表した L01-048 のいずれとも等長ではありません。これで、知られている等長類は **少なくとも9つ** になります。

| ラベル | グラム行列 | 証明書 |
|---|---|---|
| 181-0 | [gram/181-0.txt](gram/181-0.txt) | [lattices/181-0.json](lattices/181-0.json) |
| 212-0 | [gram/212-0.txt](gram/212-0.txt) | [lattices/212-0.json](lattices/212-0.json) |
| 235-0 | [gram/235-0.txt](gram/235-0.txt) | [lattices/235-0.json](lattices/235-0.json) |
| 426-2 | [gram/426-2.txt](gram/426-2.txt) | [lattices/426-2.json](lattices/426-2.json) |

## 構成と分類

48次元極値偶ユニモジュラー格子の自己同型群が部分群 $D\cong C_3\times C_3$ を含み、 $D$ にある四つの位数3の部分群の固定格子の階数が $16,16,8,8$ であるとします。この条件を満たす格子は、等長を除いて上の4例で尽くされます。

$W=E_8$ とし、 $(W/3W)^6$ の24次元自己直交部分空間の $W^6$ における逆像を $\sqrt{3}$ で割って格子を構成します。証明書の `G` は $W$ のグラム行列で、 `H` の行がこの逆像の基底をなします。したがって $H G^{\oplus 6} H^{\mathsf T}=3\,\mathrm{Gram}$ です。 `s` と `r` は $D$ を生成し、行ベクトルに右から作用します。 `T`, `S`, `B0`, `B1`, `B2`, `Xi` の意味と等長類の区別については[速報の第2・3節](note/note.ja.pdf)をご覧ください。

## 検査

リポジトリのルートで以下を実行します。Python 3.10 以降の標準ライブラリだけで動作します。

```sh
python3 -B verify.py lattices/*.json
```

新しい4例と後述の $L_\ast$ について、 `Gram` が `gram/` 内の空白区切りの行列と一致すること、対称性、偶性、正定値性、行列式1、貼り合わせの式、群作用、最小ノルム6を確認します。ノルムは長さの2乗です。5例合わせて約10秒で終わります。

各格子について、 $z$ 座標への射影が零の場合を別に調べます。非零の場合は $6080\cdot3^6+480\cdot5\cdot27\cdot3^4=9{,}681{,}120$ 組の候補を部分和の照合で検査します。第1項は射影の非零成分が6個、第2項は5個の場合です。各行に `collisions=0` と表示されます。新しい4例では、第3節で定義した対 $(L,D)$ の不変量 `rho` も表示します。分類のための全探索と Sylow 部分群の正規化群の計算は別に行いました。

## L01-048 の独立な構成

固定格子の階数を $0,16,16,16$ として独立に構成した [$L_\ast$](gram/Lstar.txt)（[証明書](lattices/Lstar.json)）は、L01-048 と同じ等長類に属します。[整数行列](isometry/L01-048_to_Lstar.json) $P$ は $P G_\ast P^{\mathsf T}=G_{\text{L01-048}}$ を満たします。

[L01-048.txt](https://github.com/Eric-Kubischta/extremal-lattices/blob/32369f682dc94d6809a69937732731e6f340f507/grams/048/L01-048.txt) を **Download raw file** で改行を変えずに保存し、以下を実行します。スクリプトはファイルの SHA-256 を確認してから等長写像を検査します。

```sh
python3 -B verify_isometry.py L01-048.txt
```

## ライセンス

データ（`gram/`, `lattices/`, `isometry/`）は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)、コード（`*.py`）は [MIT](LICENSE) です。
