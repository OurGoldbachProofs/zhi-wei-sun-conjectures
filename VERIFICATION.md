# 核验记录 / Verification notes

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

## A160324 第一、二问 / Representation theorems

2026-12-20，使用 [Goldbach f4f4a47085](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/f4f4a470852636753212dc4012a21667b3eeb4d5)。[第一问](CATALOG.md#a160324-goal-1)和[第二问](CATALOG.md#a160324-goal-2)的递归导入分别覆盖 866 和 914 个本地模块，含入口。两者均导入已有的 Dirichlet 零点证明。新增 74 个模块，清单现有 1,413 个文件和 24 条任务记录。

新增两项采用 Goldbach 公开核验记录和归档源文件检查。本次没有在本机独立重编新增两项的完整依赖，也未独立复跑其公理检查。可按下列命令逐题复核。此前八项重编的范围保持不变。

```sh
python3 audit.py
python3 audit.py --lean --task L-oeis-a160324-goal-1
python3 audit.py --lean --task L-oeis-a160324-goal-2
```

The new entries rely on the upstream Goldbach verdicts and local archive checks. Their transitive imports include the Dirichlet zero theorem. A full independent Lean replay of the two new entries remains outstanding. See [prior work](PRIORITY.md) for the relation to earlier conditional and partial results.

## 原 22 项 / Original 22 records

2026-12-20 北京时间。取自 [Goldbach 07f15cafee](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/07f15cafee1a22092d8b8d2ecd15dc860945b414)，独立检出使用 [合集 c75c9a9](https://github.com/OurGoldbachProofs/zhi-wei-sun-conjectures/commit/c75c9a9ee98d97cd0dc6fc2a15588d8ff688dae5)。

| 范围 / Scope | 结果 / Evidence |
| --- | --- |
| 22 项站内裁决 | 逐条核实 [Goldbach 公开记录与已合并 PR](CATALOG.md)。核验时间来自任务 API，合并时间来自 GitHub。 |
| 归档检查 | `python -X utf8 audit.py` 退出 0。清单内 1,335 个 Lean 模块及 4 个许可或版本文件的 SHA-256 均匹配。22 个入口与站内文件哈希一致。冻结题面哈希匹配，忽略空白后均可在入口源码中定位。 |
| 本地复编 | Windows x86-64，Lean 4.36.0，编译器 `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`。复用主仓 Mathlib 缓存。为以下八个单文件入口各生成一份临时副本，追加 `#check` 和 `#print axioms`，在上游 Lean 项目运行 `lake env lean <copy.lean>`，均退出 0。 |
| 独立检出 | `python -X utf8 audit.py --lean --task L-oeis-a190969-goal-main` 退出 0。复用已有 `.lake/packages`，重新构建这一入口，并在新文件中以冻结命题作类型检查。Lake 提示旧式导入警告。 |

八项覆盖 A157237、A160324 第五问、A179537 第四问、A190969、A208425 两问、A229232 加一分支与 A261876 第三问。每项输出均为 `[propext, Classical.choice, Quot.sound]`。其余 14 项本次未在本地重编或独立审计公理。未完成全量构建，磁盘空间有限。

依赖按固定 Git 对象中的 import 递归提取。四个入口的导入链含 [GRH Main](Migrated/lsernau/grh-lean/grh_show_term/src/Main.lean)。这是导入关系，实际使用的定理须结合证明项核对。其他外部来源包括 [OpenAI/math](https://github.com/openai/math)、[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) 和 [Open Math Agents](https://github.com/lefttosolve2/open-math-agents)。详见源码注释。各任务分别导入，避免不同投稿中同名辅助定义互相干扰。

All 22 task records and entry hashes were compared with Goldbach. Eight standalone entries were rechecked against cached Mathlib, with only the three standard axioms above. A190969 also passed the archived replay command in a separate checkout. The remaining 14 rely on the upstream verification records. A complete clean build and independent review of the mathematical provenance remain outstanding.
