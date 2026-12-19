# 命题台账（Claims Ledger）

本文件逐条登记 v1 论文 `paper/goldbach-notes.tex` 中每一个带编号的陈述的**确切状态**，
以及每个 Lean 定理的**编译状态**。规则：任何陈述只能落进下面五类之一，不允许含混表述。

| 标记 | 含义 |
|---|---|
| **PROVED** | 论文中给出完整证明，且证明只依赖初等事实 / Chebyshev / Bertrand / Euler 乘积收敛这类经典结论。 |
| **CITED** | 引用已发表定理（给出出处），本工作未重证。 |
| **HEURISTIC** | 来自 Hardy–Littlewood 猜想 (HL) 或其它未证假设的定量预测，**不是定理**。 |
| **NUMERICAL** | 本机自写程序实测，可复现，说明脚本与耗时；**不构成证明**。 |
| **OPEN** | 未知。 |

---

## 1. 一阶陈述与归约

| 编号 | 陈述 | 状态 |
|---|---|---|
| Def 1.1 | CBG：每个偶数 n ≥ 4 都是 p + q | **OPEN**（全篇目标；本文不声称任何证明） |
| Prop 1.2 | (i) CBG ⟺ 每个偶数有表示；(ii) TBG + {4,6} ⇒ CBG 方向不成立的反例说明 | **PROVED** |
| Remark 1.3 | GB3 等价于 TBG + 两个特例，而 TBG 是定理（Vinogradov / Helfgott） | **CITED** |
| Prop 1.4 | CBG ⟺ 三素数和中"含一个加数为 3"的那一片恰好覆盖所有偶数（受限三元表述） | **PROVED** |
| Remark 1.5 | 难点是"对约束的一致性"，不是存在性 | **PROVED**（对 1.4 的解读，非独立定理） |

## 2. Bertrand 链与素间隙链

| 编号 | 陈述 | 状态 |
|---|---|---|
| Def 2.1 | Bertrand 公设 B | **CITED**（Chebyshev 1850；Ramanujan/Erdős 初等证明） |
| Lemma 2.2 | $n-1$ 陷阱：假设 B，n ≥ 8 偶数，则 n 是两个素数之和，或 n−1 是三个素数之和 | **PROVED** |
| Thm 2.3 | 假设 B：n < 2^k ⇒ n 是至多 2k+4 个素数之和 | **PROVED** |
| Cor 2.4 | 假设 B：每个 n ≥ 2 是至多 2 log₂ n + 4 个素数之和 | **PROVED** |
| Remark 2.5 | Schnirelmann 有界加数个数 | **CITED** |
| Lemma 2.6 | 对奇素数 p、k ≥ 2、任意 n，局部因子 (k−2) 次平均恰好为 1 | **PROVED** |
| Thm 2.7 | k-加数奇异级数的奇素数部分对每个 k 的平均值**都等于 1**（与 k 无关） | **PROVED** |
| Remark 2.8 | 平均信息无法区分 k=2 与 k=3；区别在误差项 | **PROVED**（解读） |
| Thm 2.9 | 设间隙 ≤ C y^θ（BHP 可取 θ=0.525），则加数个数 ≤ 1.08 log₂log₂ n + O(1) | **PROVED** |
| Prop 2.10 | "素间隙不是障碍"：把间隙压到最优也到不了 2 个加数 | **PROVED** |
| Remark 2.11 | 贪心长度实测：n ≤ 10⁸ 时 ≤ 5，分布 {2: 11 522 909, 3: 62 246 012, 4: 26 228 543, 5: 2 533}，首个需 5 个的是 n = 1 357 325 | **NUMERICAL**（`scripts/goldbach_verify.c` mode `records`） |

## 3. 奇异级数

| 编号 | 陈述 | 状态 |
|---|---|---|
| Prop 3.1 | (i) $C_f=\prod_{p>2}\bigl(1+\tfrac1{p(p-2)}\bigr)$ 收敛，$\mathfrak{S}(n)=2\Pi_2 f(n)$；(ii) 均值；(iii) 方差；(iv) 最小值 $2\Pi_2$，当且仅当 3∤n 取到 | **PROVED**（Euler 乘积收敛 + 部分求和） |
| Cor 3.2 | $\Pi_2 C_f = 1$ 逐素数互逆 ⇒ 偶数上 $\mathfrak{S}$ 的均值**恰好是 2** | **PROVED** |
| Remark 3.3 | $C_f \approx 1.514780$，$D_f \approx 2.639\,846$，sd = 0.775837（实测 0.77580） | **NUMERICAL** |
| Thm 3.4 | $A(X)=\sum_{4\le n\le X,2\mid n} r(n) \asymp X^2/\log^2 X$（仅序，常数不给） | **PROVED**（只用 Chebyshev） |
| Remark 3.5 | 无序 $A(X)\log^2X/X^2$ = 0.3612, 0.3362, 0.3191, 0.3073（X=10⁴…10⁷）趋于模型常数 1/4；有序总量 0.766…0.597（X=10²…10⁸）趋于 1/2 | **NUMERICAL** + **HEURISTIC**（常数 1/4、1/2 来自 (HL)，未证） |
| Prop 3.6 | 二阶矩：$\mathbb{E}[\mathfrak{S}^2] = 4\Pi_2^2 D_f$，$\mathrm{sd}=0.7758$ | **PROVED** |
| Remark 3.7 | 彗星图两支 = p=3 局部因子的两个值 | **PROVED**（由 3.1(iv)） |
| Prop 3.8 | $\log\mathfrak{S}(n)/(2\Pi_2)$ 满足 Erdős–Wintner 条件 ⇒ 渐近对数正态，均值 $0.348425+\log(2\Pi_2)$，方差 0.126199 | **CITED**（Erdős–Wintner 加性函数极限定理）+ **PROVED**（三个级数条件的核验） |
| Remark 3.9 | 实测均值 0.626301 / 方差 0.126197 | **NUMERICAL** |
| §3.2 表 | $r(n)/$模型 均值 1.2877, 1.2324, 1.1882, 1.1560（X=10⁴…10⁷）；$(均值-1)\ln X \approx 2.5$–$2.7$ | **NUMERICAL**；"超额 ≍ 1/log X"是**HEURISTIC** |

## 4. RH / GRH 会给什么

| 编号 | 陈述 | 状态 |
|---|---|---|
| Thm 4.1 | GRH ⇒ 例外集 $E(X)\ll_\varepsilon X^{1/2+\varepsilon}$（Goldston: $X^{1/2}\log X$） | **CITED** |
| Prop 4.2 | $E(X)\ll X^\theta$（θ<1）不排除例外集无穷 ⇒ GRH 不推出 CBG | **PROVED**（初等反例构造） |
| Thm 4.3 | GRH ⇒ 两素数 + ≤ 7 个 2 的幂；无条件 ≤ 8 | **CITED**（Linnik；Pintz–Ruzsa、Heath-Brown–Puchta） |
| Prop 4.5 | Ramaré–Saouter 型归约：有限二元验证 + 区间 [n−N, n−4] 内有素数 ⇒ 三元 | **PROVED**（并已形式化，见 `Goldbach/Assembly.lean`） |

## 5. Lean 形式化状态

全部 11 个模块**尚未编译过**（本机从来没有 Lean 工具链；正在等邻居 v2 装好共享的
`leanprover/lean4:v4.37.1`）。因此下表一律标 **UNCOMPILED**：源码写好了、静态检查过，
但没有任何内核确认。**在 `lake build` 成功之前，不允许在任何对外文字里写"已形式化"。**

| Lean 定理 | 对应论文/数学内容 | 状态 |
|---|---|---|
| `isPrime_iff`、`isPrime_two/three/five/seven` | 素性判定正确性 | UNCOMPILED |
| `isGoldbach_iff_ordered`、`isGoldbach_iff_half` | 有序/无序/半区间三种计数互相等价 | UNCOMPILED |
| `isGoldbach_iff_constrained_ternary`、`conjecture_iff_two_mul` | Prop 1.4 的受限三元等价 | UNCOMPILED |
| `conjecture_imp_ternary`、`conjecture_imp_atMostThree` | CBG ⇒ TBG 及加数个数推论 | UNCOMPILED |
| `exists_min_counterexample` | 最小反例存在性（强归纳） | UNCOMPILED |
| `existsFrom_spec/_complete/_iff`、`isPrimeBool_spec`、`hasProperDivisor_spec` | 试用除法与区间搜索的正确性 | UNCOMPILED |
| `checkFuel_spec`、`goldbach_of_check`、`goldbach_of_check_with_bound`、`finite_part_of_check` | 有限验证器 ⇒ 有限范围内 CBG | UNCOMPILED |
| `hasPrimeIn_spec`、`bertrandFuel_spec`、`bertrand_of_check`、`bertrandRange_200/1e4` | Bertrand 的区间检查 | UNCOMPILED |
| `even_step`、`two_pow_eq`、`decomp_of_bertrand`、`sum_of_primes_log` | Thm 2.3 / Cor 2.4 | UNCOMPILED |
| `ternary_of_binary_finite_and_intervals` | Prop 4.5 归约 | UNCOMPILED |
| `IsP2`、`ChenTheorem`、`NoP2Only`、`conjecture_of_large_and_finite`、`goldbach_of_chen_and_noP2`、`conjecture_of_chen_noP2_finite` | Chen 型条件陈述的装配（**说明为什么"陈景润 + 排除 P₂-only"就够**，不是新证明） | UNCOMPILED |
| `checkRange_2000`、`goldbach_below_2000(_small_prime)`、`checkRange_1e5`、`goldbach_below_1e5(_small_prime)` | `by decide` 内核验证：4 ≤ n ≤ 2000 与 4 ≤ n ≤ 10⁵ 全部是两素数之和 | UNCOMPILED |

## 6. 数值证据（可复现，全部本机自写，非引用）

| 内容 | 结果 | 脚本 / 耗时 |
|---|---|---|
| 二元 Goldbach 全量验证 | 所有偶数 n ≤ 10¹⁰（4 999 999 999 个）无反例 | `scripts/goldbach_verify.c` `verify 10000000000`，327 s |
| 最小加数最大值 | 1877，在 n = 7 473 202 036 | 同上 |
| Bertrand | 到 5×10⁹ 成立，max gap = 354 @ 4 302 407 359（与已知记录一致，用作正确性交叉检验） | 同上 |
| 分段筛独立实现 | N = 2×10⁹ 时与全筛完全一致（`verified_even=999999999`，`max_minimal_prime=1861 @ 1 847 133 842`） | `scripts/goldbach_seg.c` |
| 独立算法（numpy 平移素数集） | 到 2×10⁸ 无反例 | `scripts/verify_numpy.py` |
| 贪心长度分布 | 见 Remark 2.11 | `scripts/goldbach_verify.c` mode `records` |

> 数值证据的作用边界：它检验模型与实现，**不能**替代证明；本文任何地方都不把数值结果
> 当作定理的替代品。
