# 孙智伟猜想的 Lean 证明与反例 / Zhi-Wei Sun’s conjectures in Lean

[英文手稿 · PDF 与 arXiv 源码包](papers/README.md) · [逐题目录 · 24 项](CATALOG.md) · [公开先例对照](PRIORITY.md) · [可机读记录](results.json) · [Goldbach 研究台](https://www.goldbach.tech/problems/oeis/) · [复现脚本](audit.py)

**连续多边形数猜想。** 对每个整数 $m\ge3$，每个非负整数都能写成从 $m+1$ 边形数到 $2m$ 边形数各一个的和，且所有下标非负。特别地，$m=3$ 给出平方数、五边形数、六边形数各一个的表示。见 [quietsmile 的三项证明](CATALOG.md#a160324-goal-1)、[u5n 的一般证明](CATALOG.md#a160324-goal-2) 和[英文手稿](papers/A160324-representations/)。

本集有 14 篇英文研究稿。A160324 的表示定理和第五问反例分别成文。正文注明先行工作、证明依赖、计算证书和 AI 参与。稿件尚待数学审阅，未提交 arXiv。Lean 核验的对象为目录中所列声明，手稿中的推导须另行审读。

每个非负整数都能写成一个三角数、一个平方数和一个五边形数之和吗？[A240088](CATALOG.md#a240088) 的答案是肯定的。另一个看似相近的问题要求任意三种连续阶数的多边形数之和覆盖所有充分大的整数。[A160324 第五问](CATALOG.md#a160324-goal-5) 给出反例，阶数取 34、35、36 时会漏掉无穷多个整数。

本集按孙智伟提出的具体问题编排，收录 Goldbach.tech 的 **13 个 OEIS 条目、18 项证明、6 项反驳**。计数单位是已核验的任务。同一条目可能有多问。每项均链接到提交者、原始题面、合并记录与 Lean 源码。部分结果复用了已有证明或方法。本站收录时间不代表首证时间。

This collection covers 24 Goldbach.tech verdicts on questions posed by Zhi-Wei Sun across 13 OEIS entries. Eighteen prove the recorded statement and six prove its negation. For every integer $m\ge3$, every nonnegative integer is a sum of one polygonal number of each order from $m+1$ through $2m$, with all indices nonnegative. The case $m=3$ gives a square, a pentagonal number and a hexagonal number. The two new entries, A240088 and the three A237720 tasks import the Dirichlet GRH development. Independent local checks cover a subset. See [prior work](PRIORITY.md) for the precise scope of the comparison.

## 证明 / Proofs

| OEIS | 已证明的范围 / Scope | 任务数 |
| --- | --- | ---: |
| [A160324](CATALOG.md#a160324-goal-1) | 平方、五边形及六边形数，以及所有 $m\ge3$ 的连续多边形数表示 · Consecutive polygonal sums | 2 |
| [A240088](CATALOG.md#a240088) | 三角数、平方数与五边形数之和，三个下标均非负 · Universal polygonal sum | 1 |
| [A232616](CATALOG.md#a232616-conjecture-2) | 四个变量均大于 1 时，两个方程 $x^n\pm n=y^m$ 的全部解 · Complete solution lists | 2 |
| [A237720](CATALOG.md#a237720-conjecture-1) | 整数加减素数后开方取整为素数，含减法的唯一性分类 · Primes and integer square roots | 3 |
| [A217785](CATALOG.md#a217785-goal-3) | $1+2X+\cdots+(n+1)X^n$ 的有理不可约性及模素数判据 · Irreducibility | 2 |
| [A229232](CATALOG.md#a229232-goal-4) | 阶大于 7 的有限域上，两种相邻乘积条件的环排列 · Circular permutations | 2 |
| [A248123](CATALOG.md#a248123-problem) | 每个正整数都有满足 Catalan 数整除条件的互素乘子 · Catalan divisibility | 1 |
| [A179537](CATALOG.md#a179537-goal-2) | 两个交错和的模素数平方同余 · Alternating sums | 2 |
| [A190969](CATALOG.md#a190969-goal-main) | 递推加权的中心二项式立方和，限模平方结论 · Weighted binomial sum | 1 |
| [A208425](CATALOG.md#a208425-goal-2) | 按素数模三分类的两条同余 · Two congruences | 2 |

## 反驳 / Refutations

| OEIS | 反例所否定的断言 / Scope | 任务数 |
| --- | --- | ---: |
| [A157237](CATALOG.md#a157237-goal-main) | 素数与两项二幂的混合表示，原例外清单遗漏了一个下标 · Incomplete exception list | 1 |
| [A160324](CATALOG.md#a160324-goal-5) | 连续三阶多边形数的最终表示性 · Failure of eventual representation | 1 |
| [A234360](CATALOG.md#a234360-conjecture-1) | 欧拉函数指数与素数的三问，反例分别为 4722、7588、3998 · Three prime assertions | 3 |
| [A261876](CATALOG.md#a261876-conjecture-3) | 历史七组系数的联合四平方断言在 (42,98,14)、n=56271 处失败，后续论文已删去这组系数 · Historical four-square claim | 1 |

**收录边界**　以 [Goldbach 主仓快照](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/f4f4a470852636753212dc4012a21667b3eeb4d5) 和 2026-12-20 北京时间查询的 OEIS 分站为据。逐项比对 OEIS 评论与署名。孙智伟的 [24 猜想 A281976](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a281976) 在本次查询时仍开放。A079727 中 Peter Bala 的后续问题不计入本集。欢迎提供遗漏项的原始出处和验收记录。

## 如何复核 / Reproduction

在安装了 Git、Python 3.10+ 和 elan 的机器上，从仓库根目录运行以下命令。建议使用 Linux x86-64。首条命令只检查归档和题面。后两条 Lean 命令可按需选择单题或全量。

```sh
python3 audit.py
lake env lean --version
lake exe cache get
python3 audit.py --lean --task L-oeis-a190969-goal-main
python3 audit.py --lean
```

Lean 4.36.0 · [Mathlib 固定版本](https://github.com/leanprover-community/mathlib4/commit/fc4f59e577feb1a4956671bc04ac18aaaf8cd842)。`lake build` 默认构建收录的 Conjectures 模块。脚本逐题构建，在独立 Lean 环境中用 `example` 对照冻结声明或其否定，执行 `#check` 和 `#print axioms`。对导入 [Main](Migrated/lsernau/grh-lean/grh_show_term/src/Main.lean) 的任务另查 Dirichlet L 函数非零定理。公理检查仅接受 `propext`、`Classical.choice` 和 `Quot.sound`。

核验范围及限制见 [验证记录](VERIFICATION.md)。完整重编包含大型外部数论证明，需要充足的磁盘和内存。The verification script builds each selected module and checks its type and axioms in isolation. See [verification notes](VERIFICATION.md) for what was actually run.

## 来源与引用 / Sources and citation

猜想归属孙智伟。站内贡献者与早期工作见[分题目录](CATALOG.md)和各文件原注释。引用时请注明 OEIS 编号、具体分支、原证明者、站内贡献者和固定提交。项目由 OurGoldbachProofs 整理，未获提问者审阅或背书的条目不作此类声明。

源码取自 [Goldbach](https://github.com/CGandGameEngineLearner/goldbach-proofs)，沿用 [Apache-2.0](LICENSE) 及各文件署名。题面参考 [The Formal Conjectures Authors](https://github.com/google-deepmind/formal-conjectures/tree/main/FormalConjectures/OEIS) 和 [OEIS](https://oeis.org/)（[CC BY-SA 4.0](https://oeis.org/wiki/Legal_Documents)）。GRH 依赖保留[署名](Migrated/lsernau/grh-lean/grh_show_term/ATTRIBUTION.md)和[声明](Migrated/lsernau/grh-lean/grh_show_term/NOTICE)。[组织规范](https://github.com/OurGoldbachProofs/math-repository-standard/tree/8d27ff95a6cb21294d056a32c8e4d9789b94feb7)。
