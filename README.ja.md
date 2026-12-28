# 48次元の新しい極値偶ユニモジュラー格子4類

[English](README.md) | **日本語**

*研究速報、2026年12月*

最小ノルム6の48次元偶ユニモジュラー格子、すなわち極値格子を4つ与えます。

| ラベル | グラム行列 | 証明書 |
|---|---|---|
| 181-0 | [gram/181-0.txt](gram/181-0.txt) | [lattices/181-0.json](lattices/181-0.json) |
| 212-0 | [gram/212-0.txt](gram/212-0.txt) | [lattices/212-0.json](lattices/212-0.json) |
| 235-0 | [gram/235-0.txt](gram/235-0.txt) | [lattices/235-0.json](lattices/235-0.json) |
| 426-2 | [gram/426-2.txt](gram/426-2.txt) | [lattices/426-2.json](lattices/426-2.json) |

4つは互いに非同型です。また、既知の極値格子 P48p, P48q, P48n, P48m とも、[Kubischta と Teixeira](https://github.com/Eric-Kubischta/extremal-lattices) が2026年12月23日に発表した格子とも同型ではありません。後者の格子には、私たちも異なる構成から独立に到達しました（下の [L\*](#格子-l) を参照）。

## データ

`gram/<label>.txt` は、格子の基底に関する 48 × 48 の整数グラム行列です。1行に行列の1行を空白区切りで書いています。ノルムは長さの2乗です。

`Lstar` という名前のファイルは、下で述べる格子 L\* のものです。`lattices/<label>.json` は、同じ行列を `Gram` として含みます。さらに、検査に使う次のデータも含みます。

- 位数3の可換な2つの等長変換 `s` と `r`。行ベクトルに右から作用する整数行列です（x ↦ xs）。
- 構成データ `G`, `T`, `H`。

## 検査

Python 3.10 以降の標準ライブラリだけで動きます。

```sh
python3 -B verify.py lattices/*.json
```

スクリプトは各格子について、グラム行列が `gram/<label>.txt` と一致し、対称、偶、正定値で、行列式が1であることを確かめます。また、`s` と `r` が等長変換で、C3 × C3 を生成することも確かめます。最後に、下の貼り合わせの記述を使って最小ノルムが6であることを証明します。短いベクトルの候補となる 9,681,120 通りの組をすべて列挙し、ノルム2と4のものがないことを示します。全体で約10秒かかります。

## 構成

T を E8 の固定点のない位数3の自己同型とします。各格子は、√3·E8⁶ を F3 上で貼り合わせ、√3 で割って得られます。群 D = ⟨s, r⟩ ≅ C3 × C3 は、各 E8 成分に T のべきで作用します。D の4つの位数3部分群の固定格子の階数は 16, 16, 8, 8 で、D 全体で固定される非零ベクトルはありません。

この階数を固定します。貼り合わせのデータ（上段の代表931個）を全探索すると、極値となる貼り合わせはちょうど37個です。これらは同型を除いてちょうど上の4つの格子になります。特に、このような C3 × C3 の作用をもつ48次元極値偶ユニモジュラー格子は、この4つのいずれかと同型です。

## 格子 L\*

同じ方法を固定格子の階数 (0, 16, 16, 16) に適用すると、もう1つの極値格子 L\* が得られます。データは [gram/Lstar.txt](gram/Lstar.txt) と [lattices/Lstar.json](lattices/Lstar.json) にあります。

L\* は、Kubischta と Teixeira が [*Extremal lattices from quantum stabilizer codes*](https://github.com/Eric-Kubischta/extremal-lattices)（研究速報、2026年12月23日）で発表した格子 L01-048 と同型です。2つの構成は異なり、互いに独立に行われました。両氏の構成は法2によるもので、偶ユニモジュラー格子 M に対し、M/2M の量子スタビライザー符号から 2L ⊆ M を満たす偶ユニモジュラー格子 L を選びます。私たちの構成は、√3·E8⁶ を F3 上で貼り合わせます。

具体的な同型写像は [isometry/L01-048_to_Lstar.json](isometry/L01-048_to_Lstar.json) にあります。これは P · Gram(L\*) · Pᵗ = Gram(L01-048) を満たす整数行列 P です。確かめるには、両氏のリポジトリから `grams/048/L01-048.txt` をダウンロードし、次を実行します。

```sh
python3 -B verify_isometry.py L01-048.txt
```

## ライセンス

データ（`gram/`, `lattices/`, `isometry/`）: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。コード（`*.py`）: [MIT](LICENSE)。
