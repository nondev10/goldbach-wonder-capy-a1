# 哥德巴赫猜想：一份诚实的攻坚报告

> **结论先行**
> 1. 二元哥德巴赫猜想（CBG）**仍然是公开问题**。本报告不包含它的证明。
> 2. 本报告交付的是一套**能被 Lean 内核检验**的、关于 CBG 能证明的部分，以及一条可复现的计算验证阶梯。
> 3. 明确列出"如果真的想证，缺的到底是什么"，并把其中能形式化的部分（Chen 结构、parity barrier、阈值+有限验证的装配）写成机器可检的依赖关系。

---

## 1. 我做了什么（三层）

### L0 · 逻辑层：能证明的归约

`Goldbach/Basic.lean`

| 定理 | 内容 |
| --- | --- |
| `conjecture_imp_ternary` | CBG ⇒ 三素数猜想（奇数 `n ≥ 7` ⇒ `n = 3 + p + q`） |
| `conjecture_imp_atMostThree` | CBG ⇒ 每个 `n ≥ 2` 是 ≤ 3 个素数之和 |
| `isGoldbach_iff_ordered` / `_iff_half` | 分拆可排序、较小素数可取 `≤ n/2` |
| `exists_min_counterexample` | 若不成立，则存在最小反例（所有更小的偶数都成立） |

### L1 · 数学层：真正的定理（带具名假设）

`Goldbach/Decomp.lean`

```
BertrandPostulate → ∀ n ≥ 2, ∀ k, n < 2^k →
    ∃ l, (每个元素是素数) ∧ l.sum = n ∧ l.length ≤ 2k + 4
```

即：**在 Bertrand 公设下，每个 `n ≥ 2` 都是 `O(log n)` 个素数之和**（Schnirelmann 路线的初等雏形）。

证明里有一步是真坑，教科书通常跳过，形式化时必须处理：贪心取 `p ∈ (n/2, n]` 后余数 `r = n − p`；当 `p = n − 1` 时 `r = 1`，无法继续。处理办法是对 `⌊n/2⌋ − 1` **再用一次 Bertrand**：得到的 `q` 要么满足 `n/2 < q ≤ n − 2`（可以继续递归），要么 `q = n/2`，于是 `n = q + q` 本身就是两素数之和。

### L1' · 论文层（`paper/goldbach-notes.pdf`，7 页，pdflatex 可编译）

这些是**纸面证明**（数学上完整，但尚未进 Lean）：

| 结果 | 内容 | 状态 |
| --- | --- | --- |
| Thm 2.2 | Bertrand ⇒ 每个 `n < 2^k` 是 ≤ `2k+4` 个素数之和 | 已在 Lean（`decomp_of_bertrand`）|
| Lemma 2.1 | `p = n−1` 陷阱：第二次应用 Bertrand 的处理 | 已在 Lean（`even_step`）|
| Cor 3.2 | `𝔓₂·C_f = 1` ⇒ 偶数上奇异级数均值**恰好 2**（`Σ𝔖(n) = X + O(log²X)`）| 仅纸面 + 数值 |
| Prop 2.5 | 用 Baker–Harman–Pintz 间隙界把 `O(log n)` 改进到 **`O(log log n)`**；Cramér 型间隙给 `O(log* n)` | 仅纸面 + 数值 |
| Prop 3.3 | 奇异级数二阶矩：`sd(𝔖) = 0.775837`（实测 0.77580），`min 𝔖 = 2𝔓₂ = 1.32032` | 仅纸面 + 数值 |
| Thm 3.3 | 无条件 `A(X) ≍ X²/log²X`（只借 Chebyshev）| 仅纸面 + 数值 |
| Prop 5.1 | Ramaré–Saouter 归约（有限验证 ⇒ 三元）| 已在 Lean（`ternary_of_binary_finite_and_intervals`）|
| Prop 4.2 | `E(X) ≪ X^θ` 不排除无穷多例外 ⇒ GRH ⇏ CBG | 仅纸面（一行反例）|

### L2 · 计算层：内核验证阶梯

`Goldbach/Check.lean` 定义检查器 `checkRange N B = true`（"每个偶数 `4 ≤ n ≤ N` 都有一个分拆，其较小素数 `< B`"），并**证明**它蕴含 `IsGoldbach`。于是具体区间只需要一次内核求值。

`Goldbach/Sieve.lean` 把"素数判定"这件可计算的事与数学谓词 `IsPrime` 严格对应（`isPrimeBool_spec`），这是让 `decide` 的结论具有数学意义的桥梁。

`Goldbach/Assembly.lean` 把"证明的结构"形式化：

| 定义/定理 | 含义 |
| --- | --- |
| `ChenTheorem` | 1+2：充分大偶数 = 素数 + `P₂`（Chen 1966/73，未在此形式化） |
| `NoP2Only` | **parity barrier 的精确形式**：大偶数不会出现只有 `p + a·b` 的表示 |
| `conjecture_of_large_and_finite` | 阈值 + 有限验证 ⇒ CBG（所有 GRH 条件结果的逻辑骨架） |
| `goldbach_of_chen_and_noP2` | Chen + 无 P₂ 障碍 ⇒ 大偶数全是两素数之和 |

---

## 2. 数值阶梯（实测，可复现）

| 手段 | 范围 | 结论 | 用时 |
| --- | --- | --- | --- |
| 自写 C 分段筛（逐点搜索） | 所有偶数 `n ≤ 10¹⁰` | 全部有分拆，零反例 | 327 s |
| 同上，Bertrand 交叉 | `n ≤ 5×10⁹` | 全部成立，最大素间隙 354 @ 4 302 407 359 | 同上一次运行 |
| 独立的 numpy "平移素集"算法 | `n ≤ 2×10⁸` | 交叉验证（不同算法） | ~2 min |
| Lean 内核 `decide` | 见 `docs/FRONTIER.md` | 机器**证明**（非证据） | 见该文件 |

数据点：
- 最小加数的记录：`p_min = 1877` 首次出现在 `n = 7 473 202 036`（范围内）。完整记录表见 `scripts/records_1e10.csv`，与已知序列（4, 6, 12, 30, 98, 220, 308, 556, 992, 2642, …）逐项一致。
- 最大素间隙 354 @ `4 302 407 359` 是**已知记录**，本实现独立复现 —— 这是对筛子的强交叉校验。
- 文献参照（`RESEARCH.md` §6）：Oliveira e Silva–Herzog–Pardi 用 781.8 CPU 年做到 `4×10¹⁸`，最小加数记录 9781。

---

## 3. 为什么"证不出来"不是因为我偷懒：五道结构性障碍

1. **Parity barrier**：筛法在结构上无法区分 `Ω(m) = 1` 与 `Ω(m) = 2`；`1+2` 已经是纯筛法的极限。
2. **平均 vs 逐点**：圆法对二元问题只能控制 `∫|S|⁴`（Vaughan Thm 3.5），因此只能得到 `E(n) ≪ n(log n)^{−A}` 这类**平均**结论；逐点需要次弧上的平方根抵消。
3. **变量数不足**：三元能用 Vinogradov 中值定理（`L³` 输入），二元没有等价物。
4. **无代数刚性**：与 FLT 不同，加性结构没有可利用的模形式/伽罗瓦表示。
5. **"除有限例外"型定理无法收紧到零例外**：历史上每次收紧都需要新机制（Chen 的 switching、Helfgott 的显式圆法）。

这些障碍在 `docs/RESEARCH.md` 里有逐条的技术细节与文献出处。

---

## 4. 我明确**没有**做到的事

1. **CBG 的证明**——不存在，我也不会伪造。
2. **`BertrandPostulate` 的完整形式化**（Erdős 的二项式系数证明）。它作为具名假设出现；本仓库用内核验证了 `n ≤ 2000` 与 C 程序验证到 `5×10⁹`。这是本仓库最显眼的"缺口"，已在 `docs/FRONTIER.md` 标注。
3. **`native_decide` 层**：刻意不用（它把可信度从"内核"降到"编译器"）。

---

## 5. 如果继续推进，下一步是什么

1. 形式化 Bertrand（Erdős 证明）：需要素数唯一分解 + 二项式系数的 `p`-进赋值 + 显式数值估计，估计 500–1500 行。
2. 把 `checkRange` 升级为"带证明的筛表"（用一次 `O(N log log N)` 的筛选代替每个 `n` 的试除），可把内核验证区间推高 1–2 个数量级。
3. 若要碰真正的分析路线，则需要 `PNT`/显式公式/圆法——那已经进入 Mathlib 生态（参考 `RESEARCH.md` §7 列出的 2026 年既有形式化项目），与本仓库的零依赖定位不同。

---

## 6. 附：关于"RH/GRH 已证"这条消息对本题的精确含义（2026-12-19 追加）

公开材料显示（arXiv:2608.13637 与 Lean FRO/Mathlib 联合声明）：

- 2026-08 的 arXiv 论文证明的是**部分结果**：≥2/3 的 ζ 零点单重且在临界线上，≥5/6 互异。
- 2026-11 的 Lean 发布**声称**完整 RH 并通过了内核与多个独立 checker 的复核；争议集中在 `anyGeometry := fun _ _ _ => True` 这类恒真谓词与"名字—内容"不对应（约 200 条以文献命名的引理并未使用所述文献）。当前公开讨论的共识是"形式上过、语义上待厘清"。

**对 CBG 的含义（关键）**：即使 GRH 成立，
- GRH ⇒ $E(X)\ll_\varepsilon X^{1/2+\varepsilon}$（Hardy–Littlewood 1924；Goldston 1992: $X^{1/2}\log X$）——这是**平均型**上界，允许无穷多例外（第 4 节 Prop 4.2 给了反例构造）；
- GRH ⇒ Linnik 型：每个充分大偶数 = 两素数 + 至多 7 个 2 的幂（无条件 8 个）。

因此 **RH/GRH 的证明不推出哥德巴赫猜想**。详见 `paper/goldbach-notes.pdf` 第 4 节。

---

## 7. 附：quasi-RH 已（被宣称）证出 —— 对 CBG 的含义（2026-12-27 追加）

- 2026-09/10 的 OpenAI 手稿声称**一切 Dirichlet $L$（含 $\zeta$）在 $\Re s>7/8$（或 $11/12$）无零点**（quasi-RH；见 Tao 2026-10 的博客与 Li–Liu arXiv:2610.26756 引言）。比 GRH 弱得多。
- 在 quasi-RH 下，文献已有：Goldbach 例外集 $E_+(N)\ll N^{1/2}(\log N)^{100}$（Li–Liu arXiv:2610.26756）。**仍不含"每个"**。
- **新的条件链（我们的判断）**：Lü–Wang–Wu arXiv:2610.20242v2 的 **Remark 3** 声称在 quasi-RH 下
  $\sum_{n\le x}\Lambda(n)\mu(n+h_1)=o(x)$ 对一切 $h_1\asymp x$；取 $x=N,h_1=-N$ 得 $F(N)=o(N)$ ⇒ **CBG**。
  该 Remark **无证明**（"leave the details"），所以只能写作条件定理。见 `paper/LWW_AUDIT.md`。
- 同轮خرى：Lichtman arXiv:2611.28392 定量证了**二点 Chowla** $\sum_{n\le x}\mu(n)\mu(n+1)\ll_\varepsilon x(\log x)^{-1+\varepsilon}$。
- 结论一句话：**反映在"条件前沿"上的新弱条件是 quasi-RH；但逐点 CBG 仍缺一个（未证的）细节。**
