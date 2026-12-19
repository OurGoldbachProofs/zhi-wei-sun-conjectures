# 维护说明

遵循 [OurGoldbachProofs 数学成果仓库规范](https://github.com/OurGoldbachProofs/math-repository-standard/blob/main/skills/math-repository-standard/SKILL.md)。保留原证明、署名和许可证。更新时逐条核对 OEIS 评论的提问者、Goldbach 任务状态、冻结声明、入口哈希和合入记录。反驳须导入实际的 `Cuts.Refute…`。不要把开放题、原题的其他分支或历史优先权计入结题数。

保持上游工具链与依赖锁定。更新 `results.json`、`SHA256SUMS`、首页及 `CATALOG.md` 后执行 `python audit.py`，并在资源允许时执行 `python audit.py --lean`。如生成新论文，作者栏用 OurGoldbachProofs，逐项署名保留在致谢与仓库记录中。
