# 公开先例与证明范围 / Prior work and scope

检索日期为 2026 年 12 月 20 日。检索包括 GitHub 公开提交与 PR、arXiv、Zenodo、OpenAlex、OEIS 和 Left to Solve，按题号及数学表述交叉比对。下文时间用 UTC，合并记录见[逐题目录](CATALOG.md)。我们区分数学命题、证明所需的输入和公开的形式化代码。检索无法排除未被索引或以其他形式发表的结果。

## 连续多边形数 / Consecutive polygonal numbers

[孙智伟 2009 年原题](https://oeis.org/A160324)要求每个非负整数都能写成从 $m+1$ 到 $2m$ 各阶多边形数之和，所有下标非负。对 $m=3$，三项分别是平方数、五边形数和六边形数。这里的结论不包含三项加余数的加强版。第五问另有[反例](papers/A160324/)。

* 2026 年 11 月至 12 月，Left to Solve 已分别处理 [$m=4$](https://github.com/lefttosolve2/open-math-agents/pull/110705)、[$m=5$](https://github.com/lefttosolve2/open-math-agents/pull/239245)、[$m=6$](https://github.com/lefttosolve2/open-math-agents/pull/110140)、[$7\le m<66$](https://github.com/lefttosolve2/open-math-agents/pull/16279) 和 [$m\ge66$](https://github.com/lefttosolve2/open-math-agents/pull/27384)。这些结果覆盖 $m\ge4$。
* 对 $m=3$，12 月 2 日的[预印本](https://zenodo.org/records/24763614)给出 GRH 条件下的证明。[非平方自由分支](https://github.com/lefttosolve2/open-math-agents/pull/247552)另有公开实现。归档源码保留[移植和署名说明](Conjectures/Oeis/A160324Goal1/Multipliers.lean#L6-L11)。
* 12 月 20 日 [quietsmile 的三项证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12814)于 03:29:04 合入。[u5n 的一般证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12822)于 04:13:41 合入，引用三项证明、A240088 和三平方定理。参见[手稿](papers/A160324-representations/)。

在此次检索中未发现更早同时覆盖所有 $m\ge3$ 的完整 Lean 证明。三项情形已有条件证明，其他各阶已有公开解答。比较数学优先权时需考虑这些结果的组合及 Dirichlet 零点定理的来源。

The earlier work linked above covers every order from four onwards and includes a conditional argument for order three. We found no earlier complete Lean proof of the full range in the sources searched. The archived formalization uses the project's imported Dirichlet zero theorem. The scope of the local replay is documented in [the verification notes](VERIFICATION.md).

## 三角数、平方数和五边形数 / Triangular, square and pentagonal numbers

按[孙智伟在 A240088 的说明](https://oeis.org/A240088)，每个六边形数都是三角数。正下标时 $P_6(z)=T_{2z-1}$，零另取 $T_0$。因此上面的条件结果也给出同条件下的 A240088。[quietsmile 的证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12639)于 12 月 19 日 09:07:34 合入。它使用独立的锥域与旋转计数论证。[手稿](papers/A240088/)明确列出了 Dirichlet 零点输入和有限证书。

The earlier conditional theorem for $m=3$ also implies A240088. The separate archived proof uses rotations and a count of split primes. Its analytic input is supplied by [the imported development](Migrated/lsernau/grh-lean/grh_show_term/src/Main.lean). We count this as a separate verification task without claiming a second independent discovery of the implication.

## 两个指数方程 / Two exponential equations

[OEIS A232616 (ii)](https://oeis.org/A232616) 与[孙智伟原文](https://arxiv.org/abs/1312.1166)要求对整数 $x,y,n,m>1$ 作完整分类。加号的两解为 $5^2+2=3^3$ 和 $5^3+3=2^7$，减号的两解为 $2^5-5=3^3$ 和 $2^7-7=11^2$。[另一反例](https://arxiv.org/abs/2608.11941)针对该条目的第一问。

12 月 3 日的[奇偶性限制](https://zenodo.org/records/24769879)、[素数幂底数](https://zenodo.org/records/24803576)与[有效界](https://zenodo.org/records/24803580)只处理减号且 $m$ 为偶数的部分情形。另见 [MathOverflow 原问题](https://mathoverflow.net/q/306174) 和 Left to Solve 的[加号](https://lefttosolve.com/p/OeisA232616.conjecture_3)、[减号](https://lefttosolve.com/p/OeisA232616.conjecture_2)归约。

12 月 19 日 [quietsmile 的加号证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12648)于 10:14:21 合入，[nero-oss 的减号证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12665)于 11:44:24 合入。两份证明[共享六次高度估计模块](Conjectures/Oeis/A232616Conjecture2/Bounds.lean#L1)。此次检索未发现更早给出任一方程全部解的公开证明。

For each sign, the earliest complete classification we located is the corresponding Goldbach contribution linked above. Earlier bounds concern special cases. Both equations occur in part (ii) of the OEIS comment. See [the joint manuscript](papers/A232616/) for the argument and its dependencies.
