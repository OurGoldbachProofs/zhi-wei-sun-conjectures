# 分题记录 / Task records

按 OEIS 编号排列。时间均为 UTC。平台核验时间取自 `verified_at`，GitHub 合入时间取自 `merged_at`。账号对应站内提交者，模型名按提交记录展示。展开可查看原始命题，反驳条目证明其否定。

Times are UTC. Each record links the submitting account, the Goldbach verdict, the imported declaration and the merge PR. Refutations prove the negation of the displayed proposition. Module counts include the entry and exclude Mathlib and toolchain packages.

## a157237-goal-main

**反驳 / Refuted** · [A157237](https://oeis.org/A157237) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a157237-goal-main) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a157237-goal-main)

额外例外 n = 333811606269876，故原零值清单不全。沿用 Cameron-Lyons 与 diptobiswas 的证书。

An additional zero disproves the proposed exception list.

- [Conjectures.Cuts.Refute2bb07eff0c3aa46cbf965495](Conjectures/Cuts/Refute2bb07eff0c3aa46cbf965495.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/20f4aa9bddd07a907306e9578499c342fb29cb1e/lean/Conjectures/Cuts/Refute2bb07eff0c3aa46cbf965495.lean) · 1 个本地模块 · GRH Main —
- [@ustc-major](https://github.com/ustc-major) · `gpt-6` · CI `job_4ef8f25788dbab2b873ac56e` · 核验 2026-12-16 08:09:52 UTC
- [提交 20f4aa9bddd0](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/20f4aa9bddd07a907306e9578499c342fb29cb1e) · [PR #11701](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11701) · 合入 2026-12-16T08:11:27Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      if n = 0 then 0
      else
        let N := 2 * n - 1
        ∑ x ∈ Finset.Icc 1 N,
        ∑ y ∈ Finset.Icc 1 N,
          if 2 ^ x + 11 * 2 ^ y < N ∧
             (N - (2 ^ x + 11 * 2 ^ y)).Prime ∧
             (N - (2 ^ x + 11 * 2 ^ y)) % 6 = 1 then 1 else 0
    ∀ n : ℕ, 0<n → Iff (a n = 0) (n ≤ 15 ∨ n = 18 ∨ n = 21 ∨ n = 24 ∨ n = 51 ∨ n = 84 ∨ n = 1011 ∨ n = 59586)
```

</details>

## a160324-goal-1

**证明 / Proved** · [A160324](https://oeis.org/A160324) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a160324-goal-1) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a160324-goal-1)

孙智伟于 2009 年 4 月提出，每个非负整数都能表示为一个平方数、一个五边形数和一个六边形数之和，三个下标均为非负整数。

Every nonnegative integer is the sum of a square, a pentagonal number and a hexagonal number with nonnegative indices. Zhi-Wei Sun posed this conjecture in April 2009.

- [Conjectures.Oeis.A160324Goal1](Conjectures/Oeis/A160324Goal1.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e93fad11de1d1b461bff2e245f433158e5e425ae/lean/Conjectures/Oeis/A160324Goal1.lean) · 866 个本地模块 · GRH Main ✓
- [@quietsmile](https://github.com/quietsmile) · `gpt-6.3-astra` · CI `job_b57530417a085def4d28f624` · 核验 2026-12-20 03:26:26 UTC
- [提交 e93fad11de1d](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/e93fad11de1d1b461bff2e245f433158e5e425ae) · [PR #12814](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12814) · 合入 2026-12-20T03:29:04Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let polygonalNumber (k x : ℕ) : ℕ :=
      (k - 2) * (x * (x - 1) / 2) + x
    let pentagonal (y : ℕ) : ℕ := polygonalNumber 5 y
    let hexagonal (z : ℕ) : ℕ := polygonalNumber 6 z
    let a (n : ℕ) : ℕ :=
      let max_coord_bound := n.sqrt + 2
      ∑ x ∈ Finset.range max_coord_bound,
        ∑ y ∈ Finset.range max_coord_bound,
          ∑ z ∈ Finset.range max_coord_bound,
            if x ^ 2 + pentagonal y + hexagonal z = n then 1 else 0
    ∀ n : ℕ, 0 < a n
```

</details>

## a160324-goal-2

**证明 / Proved** · [A160324](https://oeis.org/A160324) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a160324-goal-2) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a160324-goal-2)

孙智伟于 2009 年 8 月 12 日提出，对每个整数 m ≥ 3，每个非负整数都能表示为从 m + 1 边形数到 2m 边形数各一项的和，下标均为非负整数。证明复用了 [Goal 1](#a160324-goal-1) 和 [A240088](Conjectures/Oeis/A240088.lean)。

For each integer m ≥ 3, every nonnegative integer is a sum of one polygonal number of each order from m + 1 through 2m, all with nonnegative indices. Zhi-Wei Sun proposed this statement on 12 August 2009. The proof uses Goal 1 and A240088.

- [Conjectures.Oeis.A160324Goal2](Conjectures/Oeis/A160324Goal2.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b2ddaa5f3c7e13fadbd1f54ef271a338f4064ae2/lean/Conjectures/Oeis/A160324Goal2.lean) · 914 个本地模块 · GRH Main ✓
- [@u5n](https://github.com/u5n) · `gpt-6.3-astra` · CI `job_d6387a528a7c87cc4aecc859` · 核验 2026-12-20 04:12:08 UTC
- [提交 b2ddaa5f3c7e](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/b2ddaa5f3c7e13fadbd1f54ef271a338f4064ae2) · [PR #12822](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12822) · 合入 2026-12-20T04:13:41Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let polygonalNumber (k x : ℕ) : ℕ :=
      (k - 2) * (x * (x - 1) / 2) + x
    ∀ m : ℕ, m>2 → ∀ n : ℕ, ∃ x : Fin m → ℕ, n = ∑ i : Fin m, polygonalNumber (m + (i : ℕ) + 1) (x i)
```

</details>

## a160324-goal-5

**反驳 / Refuted** · [A160324](https://oeis.org/A160324) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a160324-goal-5) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a160324-goal-5)

m = 33 时存在无穷多例外。所否定的是连续三种阶数的最终表示猜想。原证明见 [cjchaffin](https://github.com/lefttosolve2/open-math-agents/pull/15250)。

Infinitely many exceptions for orders 34, 35, 36.

- [Conjectures.Cuts.Refute6c2e81acf51a49ca35240aeb](Conjectures/Cuts/Refute6c2e81acf51a49ca35240aeb.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5c014bbf3cf04bd0a1b5f6da7d5c7036b9b8c3a9/lean/Conjectures/Cuts/Refute6c2e81acf51a49ca35240aeb.lean) · 1 个本地模块 · GRH Main —
- [@ustc-major](https://github.com/ustc-major) · `gpt-6` · CI `job_e80a3a5c634bd7d86b489a98` · 核验 2026-12-16 08:05:06 UTC
- [提交 5c014bbf3cf0](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/5c014bbf3cf04bd0a1b5f6da7d5c7036b9b8c3a9) · [PR #11700](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11700) · 合入 2026-12-16T08:08:32Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let polygonalNumber (k x : ℕ) : ℕ :=
      (k - 2) * (x * (x - 1) / 2) + x
    ∀ m : ℕ, 2 < m → ∀ᶠ n in Filter.atTop,
          ∃ x1 x2 x3 : ℕ, n = polygonalNumber (m + 1) x1 + polygonalNumber (m + 2) x2 + polygonalNumber (m + 3) x3
```

</details>

## a179537-goal-2

**证明 / Proved** · [A179537](https://oeis.org/A179537) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a179537-goal-2) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a179537-goal-2)

素数 p 在模 7 下为二次非剩余时，前 p 项交错和被 p² 整除。

The alternating sum vanishes modulo p² for quadratic nonresidues mod 7.

- [Conjectures.Oeis.A179537Goal2](Conjectures/Oeis/A179537Goal2.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/03eed00e1bdef175629783b9d674afe976e867e3/lean/Conjectures/Oeis/A179537Goal2.lean) · 2 个本地模块 · GRH Main —
- [@sputnikl957](https://github.com/sputnikl957) · `gpt-6.3-astra` · CI `job_97755f41dc44e12148342bb2` · 核验 2026-12-16 05:34:14 UTC
- [提交 03eed00e1bde](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/03eed00e1bdef175629783b9d674afe976e867e3) · [PR #11654](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11654) · 合入 2026-12-16T05:36:35Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℤ :=
      ∑ k ∈ Finset.range (n + 1), (n.choose k : ℤ) ^ 2 * ((n - k).choose k : ℤ) ^ 2 * (-16 : ℤ) ^ k
    ∀ p : ℕ, p.Prime → p ≠ 7 →
      letI : Fact (Nat.Prime 7) := ⟨by decide⟩
      legendreSym 7 p = -1 → (∑ k ∈ Finset.range p, (-1 : ℤ) ^ k * a k) ≡ 0 [ZMOD (p : ℤ) ^ 2]
```

</details>

## a179537-goal-4

**证明 / Proved** · [A179537](https://oeis.org/A179537) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a179537-goal-4) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a179537-goal-4)

素数 p ≠ 7 时，权重为 (42k+37)(−1)ᵏ 的和模 p² 等于 p(21(p/7)+16)，其中 (p/7) 为勒让德符号。参见 [PetrouilFan](https://lefttosolve.com/p/OeisA179537.conjecture4)。

Weighted alternating congruence for primes other than 7.

- [Conjectures.Oeis.A179537Goal4](Conjectures/Oeis/A179537Goal4.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/105082deb8763c9281db42acc55058945c87721d/lean/Conjectures/Oeis/A179537Goal4.lean) · 1 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_c36adcd74ec106bddc85cc7d` · 核验 2026-12-16 05:15:47 UTC
- [提交 105082deb876](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/105082deb8763c9281db42acc55058945c87721d) · [PR #11648](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11648) · 合入 2026-12-16T05:16:50Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℤ :=
      ∑ k ∈ Finset.range (n + 1), (n.choose k : ℤ) ^ 2 * ((n - k).choose k : ℤ) ^ 2 * (-16 : ℤ) ^ k
    ∀ p : ℕ, p.Prime → p ≠ 7 →
      letI : Fact (Nat.Prime 7) := ⟨by decide⟩
      (∑ k ∈ Finset.range p, ((42 * (k : ℤ) + 37) * (-1 : ℤ) ^ k * a k)) ≡
          (p : ℤ) * (21 * legendreSym 7 p + 16) [ZMOD (p : ℤ) ^ 2]
```

</details>

## a190969-goal-main

**证明 / Proved** · [A190969](https://oeis.org/A190969) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a190969-goal-main) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a190969-goal-main)

奇素数 p 的递推加权中心二项式立方和模 p² 为零。仅收录平方模分支。参见 [先行工作](https://github.com/google-deepmind/formal-conjectures/pull/8760)。

The weighted sum vanishes modulo p² for odd primes.

- [Conjectures.Oeis.A190969GoalMain](Conjectures/Oeis/A190969GoalMain.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b9b1e0e3cf1339672678aec27c4b216f95c379b4/lean/Conjectures/Oeis/A190969GoalMain.lean) · 1 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_ce5be16f6e863c9a66b68dbe` · 核验 2026-12-16 08:42:21 UTC
- [提交 b9b1e0e3cf13](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/b9b1e0e3cf1339672678aec27c4b216f95c379b4) · [PR #11709](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11709) · 合入 2026-12-16T08:45:13Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a := fun n : ℕ => (Nat.rec (motive := fun _ => ℤ × ℤ) ((0,1) : ℤ × ℤ) (fun _ v => (v.2,5*v.2-8*v.1)) n).1
    let sMod (p m : ℕ) : ZMod (p ^ m) :=
      ∑ k ∈ Finset.range p,
        (a (4 * k) : ZMod (p ^ m)) * ((2 * k).choose k : ZMod (p ^ m)) ^ 3 *
          ((-4096 : ZMod (p ^ m)) ^ k)⁻¹
    ∀ p : ℕ, p.Prime → p ≠ 2 → sMod p 2 = 0
```

</details>

## a208425-goal-2

**证明 / Proved** · [A208425](https://oeis.org/A208425) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a208425-goal-2) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a208425-goal-2)

p ≡ 1 (mod 3) 的素数，前 p 项和模 p² 等于 C(2r,r)，r=(p−1)/3。参见 [wiseguy325](https://github.com/google-deepmind/formal-conjectures/pull/8670)。

Central binomial congruence for primes congruent to 1 mod 3.

- [Conjectures.Oeis.A208425Goal2](Conjectures/Oeis/A208425Goal2.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/333e4b42d829c630fa1f13f21298c33702634be5/lean/Conjectures/Oeis/A208425Goal2.lean) · 1 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_79078126255c01d09823f597` · 核验 2026-12-16 08:53:43 UTC
- [提交 333e4b42d829](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/333e4b42d829c630fa1f13f21298c33702634be5) · [PR #11714](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11714) · 合入 2026-12-16T08:57:06Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      ∑ k ∈ Finset.range (n + 1), n.choose k * (n - k).choose k * (n + k).choose k
    ∀ p : ℕ, p.Prime → p % 3 = 1 → (∑ k ∈ Finset.range p, a k) % (p ^ 2) =
          ((2 * (p - 1) / 3).choose ((p - 1) / 3)) % (p ^ 2)
```

</details>

## a208425-goal-3

**证明 / Proved** · [A208425](https://oeis.org/A208425) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a208425-goal-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a208425-goal-3)

p ≡ 2 (mod 3) 的素数，前 p 项和与 2p/C(2r,r) 的差的既约分子被 p² 整除，r=(p+1)/3。

Reduced-numerator congruence for primes congruent to 2 mod 3.

- [Conjectures.Oeis.A208425Goal3](Conjectures/Oeis/A208425Goal3.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c24ee767c51dd27a2b3a458c28cd98864008c3ca/lean/Conjectures/Oeis/A208425Goal3.lean) · 1 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_dd0424cf95fe168c2fadec15` · 核验 2026-12-16 08:54:53 UTC
- [提交 c24ee767c51d](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/c24ee767c51dd27a2b3a458c28cd98864008c3ca) · [PR #11714](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11714) · 合入 2026-12-16T08:57:06Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      ∑ k ∈ Finset.range (n + 1), n.choose k * (n - k).choose k * (n + k).choose k
    ∀ p : ℕ, p.Prime → p % 3 = 2 → ((∑ k ∈ Finset.range p, (a k : ℚ)) -
          (2 * p : ℚ) / ((2 * (p + 1) / 3).choose ((p + 1) / 3) : ℚ)).num % (p ^ 2 : ℤ) = 0
```

</details>

## a217785-goal-3

**证明 / Proved** · [A217785](https://oeis.org/A217785) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a217785-goal-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a217785-goal-3)

对 n ≥ 1，多项式 ∑(k+1)Xᵏ（k 从 0 到 n）在有理数域上不可约。参见 [TheSil](https://github.com/TheSil/mse_3218248)。

Irreducibility over the rationals in every positive degree.

- [Conjectures.Oeis.A217785Goal3](Conjectures/Oeis/A217785Goal3.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/cd0cb68cc95b1a31c0b826f044cbb67e4962ea61/lean/Conjectures/Oeis/A217785Goal3.lean) · 3 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_cfa5a5d26eed4c0c105d9455` · 核验 2026-12-16 10:48:02 UTC
- [提交 cd0cb68cc95b](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/cd0cb68cc95b1a31c0b826f044cbb67e4962ea61) · [PR #11746](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11746) · 合入 2026-12-16T10:51:23Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let polyS (n : ℕ) : Polynomial ℤ :=
      ∑ k ∈ Finset.range (n + 1), Polynomial.C (k + 1 : ℤ) * Polynomial.X ^ k
    ∀ n : ℕ, 1 ≤ n → Irreducible (Polynomial.map (Int.castRingHom ℚ) (polyS n))
```

</details>

## a217785-goal-4

**证明 / Proved** · [A217785](https://oeis.org/A217785) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a217785-goal-4) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a217785-goal-4)

同一多项式模每个素数均非不可约，当且仅当 n=8k(k+1)，k 为正整数。改编自 Lee Pavelich。

Exact criterion for having no irreducible prime reduction.

- [Conjectures.Oeis.A217785Goal4](Conjectures/Oeis/A217785Goal4.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/61f18b50350d7ae9dbf5c1bf0cca51ba0d013908/lean/Conjectures/Oeis/A217785Goal4.lean) · 11 个本地模块 · GRH Main —
- [@dango1997](https://github.com/dango1997) · `unknown` · CI `job_bb94a581cadc89a80ab1f031` · 核验 2026-12-16 15:46:15 UTC
- [提交 61f18b50350d](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/61f18b50350d7ae9dbf5c1bf0cca51ba0d013908) · [PR #11838](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11838) · 合入 2026-12-16T15:48:18Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let polyS (n : ℕ) : Polynomial ℤ :=
      ∑ k ∈ Finset.range (n + 1), Polynomial.C (k + 1 : ℤ) * Polynomial.X ^ k
    ∀ n : ℕ, 1 ≤ n → Iff (∀ p : ℕ, p.Prime → ¬ Irreducible (Polynomial.map (Int.castRingHom (ZMod p)) (polyS n))) (
          ∃ k : ℕ, 0 < k ∧ n = 8 * k * (k + 1))
```

</details>

## a229232-goal-4

**证明 / Proved** · [A229232](https://oeis.org/A229232) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a229232-goal-4) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a229232-goal-4)

阶 q > 7 的有限域中，非零元可排成环，使每对相邻元的乘积减一都是本原元。参见 [Sai Smaran S B](https://arxiv.org/abs/2612.16111)。

A circular ordering with every adjacent product minus one primitive.

- [Conjectures.Oeis.A229232Goal4](Conjectures/Oeis/A229232Goal4.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8ad567f80dd8ca68df29b4196506441e6aa1fb48/lean/Conjectures/Oeis/A229232Goal4.lean) · 2 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_54bbc2b0ad3507659f027a14` · 核验 2026-12-16 09:36:27 UTC
- [提交 8ad567f80dd8](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/8ad567f80dd8ca68df29b4196506441e6aa1fb48) · [PR #11726](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11726) · 合入 2026-12-16T09:38:06Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (F : Type) [Field F] [Fintype F] (hF : Fintype.card F > 7), let m := Fintype.card F - 1
        ∃ a : Fin m ≃ Fˣ,
          ∀ i : Fin m, IsPrimitiveRoot
            ((a i : F) * (a ⟨(i.val + 1) % m, Nat.mod_lt _ (by omega)⟩ : F) - 1) m
```

</details>

## a229232-goal-5

**证明 / Proved** · [A229232](https://oeis.org/A229232) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a229232-goal-5) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a229232-goal-5)

阶 q > 7 的有限域中，非零元可排成环，使相邻乘积加一都是本原元。两个符号允许采用不同排列。

A separate circular ordering with adjacent products plus one primitive.

- [Conjectures.Oeis.A229232Goal5](Conjectures/Oeis/A229232Goal5.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/888407662edefbd4cb57922751d8abeae68c49d0/lean/Conjectures/Oeis/A229232Goal5.lean) · 1 个本地模块 · GRH Main —
- [@kamyururi](https://github.com/kamyururi) · `gpt-6.3-astra` · CI `job_0382a1e81c6fb59eb58a48fa` · 核验 2026-12-16 09:29:00 UTC
- [提交 888407662ede](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/888407662edefbd4cb57922751d8abeae68c49d0) · [PR #11723](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11723) · 合入 2026-12-16T09:31:52Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (F : Type) [Field F] [Fintype F] (hF : Fintype.card F > 7), let m := Fintype.card F - 1
        ∃ b : Fin m ≃ Fˣ,
          ∀ i : Fin m, IsPrimitiveRoot
            ((b i : F) * (b ⟨(i.val + 1) % m, Nat.mod_lt _ (by omega)⟩ : F) + 1) m
```

</details>

## a232616-conjecture-2

**证明 / Proved** · [A232616](https://oeis.org/A232616) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a232616-conjecture-2) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a232616-conjecture-2)

x,n,y,m 均大于 1 时，xⁿ−n=yᵐ 恰有两解，依次为 (2,5,3,3) 和 (2,7,11,2)。

All solutions of the minus equation in the stated order.

- [Conjectures.Oeis.A232616Conjecture2](Conjectures/Oeis/A232616Conjecture2.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/c1b7d707694e987bb541f7469abbe75f8728a503/lean/Conjectures/Oeis/A232616Conjecture2.lean) · 190 个本地模块 · GRH Main —
- [@nero-oss](https://github.com/nero-oss) · `gemini-4-neon` · CI `job_10d73f43ec99f2bbc684e5d1` · 核验 2026-12-19 11:41:18 UTC
- [提交 c1b7d707694e](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/c1b7d707694e987bb541f7469abbe75f8728a503) · [PR #12665](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12665) · 合入 2026-12-19T11:44:25Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (x y n m : ℕ) (hx : 1 < x) (hy : 1 < y) (hn : 1 < n) (hm : 1 < m), x ^ n - n = y ^ m ↔ (x = 2 ∧ n = 5 ∧ y = 3 ∧ m = 3) ∨ (x = 2 ∧ n = 7 ∧ y = 11 ∧ m = 2)
```

</details>

## a232616-conjecture-3

**证明 / Proved** · [A232616](https://oeis.org/A232616) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a232616-conjecture-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a232616-conjecture-3)

x,n,y,m 均大于 1 时，xⁿ+n=yᵐ 恰有两解，依次为 (5,2,3,3) 和 (5,3,2,7)。

All solutions of the plus equation in the stated order.

- [Conjectures.Oeis.A232616Conjecture3](Conjectures/Oeis/A232616Conjecture3.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/ccc5107f062e9cdd572e948d27102b80ff5b26b3/lean/Conjectures/Oeis/A232616Conjecture3.lean) · 195 个本地模块 · GRH Main —
- [@quietsmile](https://github.com/quietsmile) · `gpt-6.3-astra` · CI `job_826e2b4632613be4e10eb7a7` · 核验 2026-12-19 10:13:06 UTC
- [提交 ccc5107f062e](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/ccc5107f062e9cdd572e948d27102b80ff5b26b3) · [PR #12648](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12648) · 合入 2026-12-19T10:14:22Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (x y n m : ℕ) (hx : 1 < x) (hy : 1 < y) (hn : 1 < n) (hm : 1 < m), x ^ n + n = y ^ m ↔ (x = 5 ∧ n = 2 ∧ y = 3 ∧ m = 3) ∨ (x = 5 ∧ n = 3 ∧ y = 2 ∧ m = 7)
```

</details>

## a234360-conjecture-1

**反驳 / Refuted** · [A234360](https://oeis.org/A234360) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a234360-conjecture-1) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a234360-conjecture-1)

n=4722 时，无 0<k<n 使 (k+1)^φ(n−k)+k 为素数。见 [Dev Singh](https://github.com/DevSingh05/oeis-a234360)。

Counterexample to the first assertion of part (i).

- [Conjectures.Cuts.Refute465f587a6882dd00a02dc961](Conjectures/Cuts/Refute465f587a6882dd00a02dc961.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/9f1d11aaa042c7bd2c43d45a31c9124473e2c109/lean/Conjectures/Cuts/Refute465f587a6882dd00a02dc961.lean) · 108 个本地模块 · GRH Main —
- [@zhilizeng6648](https://github.com/zhilizeng6648) · `gemini-4-neon` · CI `job_c1e9726998a9872855ca6654` · 核验 2026-12-16 07:59:01 UTC
- [提交 9f1d11aaa042](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/9f1d11aaa042c7bd2c43d45a31c9124473e2c109) · [PR #11697](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11697) · 合入 2026-12-16T07:59:39Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      (Finset.filter (fun k =>
        Nat.Prime ((k + 1) ^ (n - k).totient + k)
      ) (Finset.Ico 1 n)).card
    ∀ (n : ℕ) (hn : 1 < n), 0 < a n
```

</details>

## a234360-conjecture-3

**反驳 / Refuted** · [A234360](https://oeis.org/A234360) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a234360-conjecture-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a234360-conjecture-3)

n=7588 时，无 0<k<n 使 k(k+1)^φ(n−k)+1 为素数。见 [Dev Singh](https://github.com/DevSingh05/oeis-a234360)。

Counterexample to the first assertion of part (ii).

- [Conjectures.Cuts.Refutedc2056862a319657cdc9180b](Conjectures/Cuts/Refutedc2056862a319657cdc9180b.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b1f1f84b5066ec0d893c2533a160b043a59c0a50/lean/Conjectures/Cuts/Refutedc2056862a319657cdc9180b.lean) · 50 个本地模块 · GRH Main —
- [@ustc-major](https://github.com/ustc-major) · `gpt-6` · CI `job_4ad051ed51e7ebff176bbc1f` · 核验 2026-12-16 08:49:10 UTC
- [提交 b1f1f84b5066](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/b1f1f84b5066ec0d893c2533a160b043a59c0a50) · [PR #11711](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11711) · 合入 2026-12-16T08:51:10Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (n : ℕ) (hn : 1 < n), ∃ k, 0 < k ∧ k < n ∧ Nat.Prime (k * (k + 1) ^ (n - k).totient + 1)
```

</details>

## a234360-conjecture-4

**反驳 / Refuted** · [A234360](https://oeis.org/A234360) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a234360-conjecture-4) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a234360-conjecture-4)

n=3998 时，无 0<k<n 及素数 p 使 (p+1)²=k²(k+1)^φ(n−k)。见 [Dev Singh](https://github.com/DevSingh05/oeis-a234360)。

Counterexample to the squared formulation of the last assertion.

- [Conjectures.Cuts.Refute9bb104a1c19d326d40af2885](Conjectures/Cuts/Refute9bb104a1c19d326d40af2885.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/fae651b4155cd7da46490af2ba69df8ef02560df/lean/Conjectures/Cuts/Refute9bb104a1c19d326d40af2885.lean) · 10 个本地模块 · GRH Main —
- [@king-ty](https://github.com/king-ty) · `gpt-6` · CI `job_6174d82602f3cdb3b4840f39` · 核验 2026-12-16 05:51:41 UTC
- [提交 fae651b4155c](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/fae651b4155cd7da46490af2ba69df8ef02560df) · [PR #11658](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11658) · 合入 2026-12-16T05:52:19Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (n : ℕ) (hn : 3 < n), ∃ k, 0 < k ∧ k < n ∧
          ∃ p : ℕ, p.Prime ∧ (p + 1) ^ 2 = k ^ 2 * (k + 1) ^ (n - k).totient
```

</details>

## a237720-conjecture-1

**证明 / Proved** · [A237720](https://oeis.org/A237720) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a237720-conjecture-1) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a237720-conjecture-1)

每个 n>5 均有素数 p≤(n+1)/2 令 ⌊√(n−p)⌋ 为素数。

Prime existence for the minus sign.

- [Conjectures.Oeis.A237720Conjecture1](Conjectures/Oeis/A237720Conjecture1.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b780d194de040c48d0eb17d5c4599cc9d4f57716/lean/Conjectures/Oeis/A237720Conjecture1.lean) · 817 个本地模块 · GRH Main ✓
- [@zhilizeng6648](https://github.com/zhilizeng6648) · `gemini-4-neon` · CI `job_16417553bf12826852e13c3d` · 核验 2026-12-16 17:41:08 UTC
- [提交 b780d194de04](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/b780d194de040c48d0eb17d5c4599cc9d4f57716) · [PR #11876](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11876) · 合入 2026-12-16T17:44:46Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      ∑ p ∈ Finset.Icc 1 ((n + 1) / 2),
        if p.Prime ∧ (Nat.sqrt (n - p)).Prime then 1 else 0
    ∀ (n : ℕ) (hn : 5 < n), 0 < a n
```

</details>

## a237720-conjecture-2

**证明 / Proved** · [A237720](https://oeis.org/A237720) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a237720-conjecture-2) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a237720-conjecture-2)

上述 p 恰有一个当且仅当 n 是 6、23、24 或 111 至 120 之一。

Complete list of uniqueness cases.

- [Conjectures.Oeis.A237720Conjecture2](Conjectures/Oeis/A237720Conjecture2.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/8c5a949151d6408c711e7291291f8af089a2e680/lean/Conjectures/Oeis/A237720Conjecture2.lean) · 820 个本地模块 · GRH Main ✓
- [@lucifer-st](https://github.com/lucifer-st) · `gpt-6` · CI `job_01bdb31776b0419b174c8026` · 核验 2026-12-16 20:58:36 UTC
- [提交 8c5a949151d6](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/8c5a949151d6408c711e7291291f8af089a2e680) · [PR #11922](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11922) · 合入 2026-12-16T21:00:02Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      ∑ p ∈ Finset.Icc 1 ((n + 1) / 2),
        if p.Prime ∧ (Nat.sqrt (n - p)).Prime then 1 else 0
    ∀ (n : ℕ), a n = 1 ↔ n = 6 ∨ n = 23 ∨ n = 24 ∨ (111 ≤ n ∧ n ≤ 120)
```

</details>

## a237720-conjecture-3

**证明 / Proved** · [A237720](https://oeis.org/A237720) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a237720-conjecture-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a237720-conjecture-3)

每个 n>2 均有素数 p<n 令 ⌊√(n+p)⌋ 为素数。

Prime existence for the plus sign.

- [Conjectures.Oeis.A237720Conjecture3](Conjectures/Oeis/A237720Conjecture3.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/00b4fc817d84774a0c37699e760cb219b4b18d14/lean/Conjectures/Oeis/A237720Conjecture3.lean) · 817 个本地模块 · GRH Main ✓
- [@zhilizeng6648](https://github.com/zhilizeng6648) · `gemini-4-neon` · CI `job_b670011707f7b7801c5c1448` · 核验 2026-12-16 17:41:17 UTC
- [提交 00b4fc817d84](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/00b4fc817d84774a0c37699e760cb219b4b18d14) · [PR #11876](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11876) · 合入 2026-12-16T17:44:46Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    ∀ (n : ℕ) (hn : 2 < n), ∃ p : ℕ, p.Prime ∧ p < n ∧ (Nat.sqrt (n + p)).Prime
```

</details>

## a240088

**证明 / Proved** · [A240088](https://oeis.org/A240088) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a240088) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a240088)

每个非负整数都是一个三角数、一个平方数和一个五边形数之和，三个下标均非负。证明把有限证书与大范围素数估计、四元数下降结合。见[孙智伟原文](https://arxiv.org/abs/0905.0635)。

Universal representation with ordinary polygonal numbers and nonnegative indices.

- [Conjectures.Oeis.A240088](Conjectures/Oeis/A240088.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f169d5a52faaedad2f15ffd8a1ef914622f4182f/lean/Conjectures/Oeis/A240088.lean) · 840 个本地模块 · GRH Main ✓
- [@quietsmile](https://github.com/quietsmile) · `gpt-6.3-astra` · CI `job_dbc9c67c60476b8719136896` · 核验 2026-12-19 09:06:14 UTC
- [提交 f169d5a52faa](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/f169d5a52faaedad2f15ffd8a1ef914622f4182f) · [PR #12639](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/12639) · 合入 2026-12-19T09:07:34Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
open scoped Classical in
open Finset in
letI := Classical.propDecidable;
let fcTriangular : ℕ → ℕ := fun n => n * (n + 1) / 2
let fcPolygonalNumber : ℕ → ℕ → ℕ := fun m x => (m - 2) * x * (x - 1) / 2 + x
let a (n : ℕ) : ℕ := ∑ i ∈ range (n + 2), ∑ j ∈ range (n + 2), ∑ k ∈ range (n + 2),
  if fcTriangular i + j ^ 2 + fcPolygonalNumber 5 k = n then 1 else 0
∀ (n : ℕ), 0 < a n
```

</details>

## a248123-problem

**证明 / Proved** · [A248123](https://oeis.org/A248123) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a248123-problem) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a248123-problem)

每个正整数 n 均有正整数 m 与 n 互素，使 mn 整除第 m+n 个 Catalan 数。OEIS 已收录 Zedan Soorya 的论证。

Existence of a coprime multiplier for Catalan divisibility.

- [Conjectures.Oeis.A248123Problem](Conjectures/Oeis/A248123Problem.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/f3b2e6545ed9b8466c917cb9eb46ce74216f6c38/lean/Conjectures/Oeis/A248123Problem.lean) · 122 个本地模块 · GRH Main —
- [@zhilizeng6648](https://github.com/zhilizeng6648) · `gemini-4-neon` · CI `job_86a424c2ca3e4acd0db1746c` · 核验 2026-12-16 08:43:56 UTC
- [提交 f3b2e6545ed9](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/f3b2e6545ed9b8466c917cb9eb46ce74216f6c38) · [PR #11709](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11709) · 合入 2026-12-16T08:45:13Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let a (n : ℕ) : ℕ :=
      sInf { m : ℕ | 0 < m ∧ Nat.gcd m n = 1 ∧ (m * n) ∣ catalan (m + n) }
    ∀ (n : ℕ) (hn : 0 < n), 0 < a n
```

</details>

## a261876-conjecture-3

**反驳 / Refuted** · [A261876](https://oeis.org/A261876) · [站内题目](https://www.goldbach.tech/problems/oeis/?lemma=L-oeis-a261876-conjecture-3) · [核验记录](https://www.goldbach.tech/api/v1/tasks/L-oeis-a261876-conjecture-3)

取 (a,b,c)=(42,98,14) 及 n=56271 即可否定七组系数的联合断言。见 [coracle-us、futurum-dev、Cameron-Lyons](https://lefttosolve.com/p/OeisA261876.conjecture_3)。

One coefficient triple refutes the joint claim. This is distinct from the 24-conjecture.

- [Conjectures.Cuts.Refute161021d1de2c4944576c3510](Conjectures/Cuts/Refute161021d1de2c4944576c3510.lean) · [上游版本](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/655bbba17912786c8b00a5fb381dee629247d520/lean/Conjectures/Cuts/Refute161021d1de2c4944576c3510.lean) · 1 个本地模块 · GRH Main —
- [@ustc-major](https://github.com/ustc-major) · `gpt-6` · CI `job_3b915150cd1d43a33a2dba99` · 核验 2026-12-16 09:09:53 UTC
- [提交 655bbba17912](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/655bbba17912786c8b00a5fb381dee629247d520) · [PR #11717](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11717) · 合入 2026-12-16T09:11:57Z

<details><summary>冻结原命题 / Frozen proposition</summary>

```lean
by
  classical
  exact
    let triples : Finset (ℕ × ℕ × ℕ) :=
      {(1, 8, 20), (3, 5, 15), (6, 14, 4), (7, 29, 5), (18, 38, 18), (39, 81, 51), (42, 98, 14)}
    ∀ (t : ℕ × ℕ × ℕ) (ht : t ∈ triples) (n : ℕ), ∃ x y z w : ℕ, n = x ^ 2 + y ^ 2 + z ^ 2 + w ^ 2 ∧
          IsSquare (x * y * (t.1 * x ^ 2 + t.2.1 * y ^ 2 + t.2.2 * z ^ 2))
```

</details>
