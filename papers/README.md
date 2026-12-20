# 孙智伟猜想研究手稿 / Manuscripts on conjectures of Zhi-Wei Sun

这里收录 14 篇英文稿，共 24 项。A160324 的两篇文章分别讨论普遍表示与 Goal 5。点击编号查看冻结题面与原始证明。每篇的最后一列是独立排版的源码包。

These AI-assisted research notes present the archived proofs and counterexamples. Some use cited external theorems, computational certificates or formal intermediate lemmas. The Lean checks apply to the archived declarations. The expositions require separate mathematical review. No arXiv submission or peer review is implied.

| 题目与证明 / Record | 主题 / Topic | 项数 | PDF | LaTeX | arXiv source |
|---|---|---:|---|---|---|
| [A157237](../CATALOG.md#a157237-goal-main) | 奇数的混合表示 | 1 | [3 页](A157237/A157237.pdf) | [TeX](A157237/main.tex) | [tar.gz](A157237/A157237-arxiv.tar.gz) |
| A160324 [Goal 1](../CATALOG.md#a160324-goal-1) · [Goal 2](../CATALOG.md#a160324-goal-2) | 连续多边形数的普遍表示 | 2 | [6 页](A160324-representations/A160324-representations.pdf) | [TeX](A160324-representations/main.tex) | [tar.gz](A160324-representations/A160324-representations-arxiv.tar.gz) |
| [A160324 Goal 5](../CATALOG.md#a160324-goal-5) | 连续三阶多边形数 | 1 | [4 页](A160324/A160324.pdf) | [TeX](A160324/main.tex) | [tar.gz](A160324/A160324-arxiv.tar.gz) |
| [A179537](../CATALOG.md#a179537-goal-2) | 二项式交错和 | 2 | [4 页](A179537/A179537.pdf) | [TeX](A179537/main.tex) | [tar.gz](A179537/A179537-arxiv.tar.gz) |
| [A190969](../CATALOG.md#a190969-goal-main) | 递推序列超同余 | 1 | [3 页](A190969/A190969.pdf) | [TeX](A190969/main.tex) | [tar.gz](A190969/A190969-arxiv.tar.gz) |
| [A208425](../CATALOG.md#a208425-goal-2) | 三重二项式乘积 | 2 | [4 页](A208425/A208425.pdf) | [TeX](A208425/main.tex) | [tar.gz](A208425/A208425-arxiv.tar.gz) |
| [A217785](../CATALOG.md#a217785-goal-3) | 加权几何和的不可约性 | 2 | [6 页](A217785/A217785.pdf) | [TeX](A217785/main.tex) | [tar.gz](A217785/A217785-arxiv.tar.gz) |
| [A229232](../CATALOG.md#a229232-goal-4) | 有限域环排列 | 2 | [6 页](A229232/A229232.pdf) | [TeX](A229232/main.tex) | [tar.gz](A229232/A229232-arxiv.tar.gz) |
| [A232616](../CATALOG.md#a232616-conjecture-2) | 指数丢番图方程 | 2 | [8 页](A232616/A232616.pdf) | [TeX](A232616/main.tex) | [tar.gz](A232616/A232616-arxiv.tar.gz) |
| [A234360](../CATALOG.md#a234360-conjecture-1) | 欧拉函数指数的三个反例 | 3 | [4 页](A234360/A234360.pdf) | [TeX](A234360/main.tex) | [tar.gz](A234360/A234360-arxiv.tar.gz) |
| [A237720](../CATALOG.md#a237720-conjecture-1) | 素数与整数平方根 | 3 | [10 页](A237720/A237720.pdf) | [TeX](A237720/main.tex) | [tar.gz](A237720/A237720-arxiv.tar.gz) |
| [A240088](../CATALOG.md#a240088) | 三角数、平方数和五边形数 | 1 | [11 页](A240088/A240088.pdf) | [TeX](A240088/main.tex) | [tar.gz](A240088/A240088-arxiv.tar.gz) |
| [A248123](../CATALOG.md#a248123-problem) | Catalan 数整除性 | 1 | [4 页](A248123/A248123.pdf) | [TeX](A248123/main.tex) | [tar.gz](A248123/A248123-arxiv.tar.gz) |
| [A261876](../CATALOG.md#a261876-conjecture-3) | 受限四平方和的历史版本 | 1 | [3 页](A261876/A261876.pdf) | [TeX](A261876/main.tex) | [tar.gz](A261876/A261876-arxiv.tar.gz) |

## 构建 / Build

在仓库根目录执行 `python3 papers/build.py`。单篇构建使用对应目录名，例如 `python3 papers/build.py A160324-representations` 构建 Goal 1、2，`python3 papers/build.py A160324` 构建 Goal 5。需要 Python 3.10+、pdfLaTeX 与 Poppler。运行 `cd papers && sha256sum -c SHA256SUMS` 检查文件完整性。

Each source archive contains only `main.tex` with an inline bibliography. The builder extracts it into a temporary directory and runs pdfLaTeX three times with shell escape disabled. Tested with TeX Live 2023 on Ubuntu. The PDF and source packages are prepared for review. Before submitting, check original authorship, licensing and arXiv policies.
