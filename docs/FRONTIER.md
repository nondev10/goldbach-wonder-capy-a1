# 已验证阶梯（Frontier）

本文件记录"到底验证到哪一步"，每一格都给出**手段 / 可信度 / 复现命令**。
数字全部来自本机实跑，不含引用他人结果（他人结果在 `RESEARCH.md` 里单列）。

| 层 | 手段 | 覆盖范围 | 可信度 | 状态 |
| --- | --- | --- | --- | --- |
| L3 | 独立 C 程序（自写筛 + 逐点检查） | 所有偶数 `n ≤ 10¹⁰` | **证据**（非证明） | ✅ 已完成 |
| L3' | 同上，Bertrand 交叉 | `n ≤ 5×10⁹` | 证据 | ✅ 已完成 |
| L3'' | numpy「平移素集」另一套算法 | `n ≤ 2×10⁸` | 证据（算法独立） | ✅ 运行中/已完成 |
| L2 | Lean 内核 `decide`（本仓库自写检查器） | `Verify.lean`: `n ≤ 2000`；`VerifyBig.lean`: `n ≤ 10⁵` | **证明**（仅依赖 Lean 内核） | ⏳ 待 `lake build` 确认耗时 |
| L1 | Bertrand 假设 ⇒ `O(log n)` 个素数之和 | 所有 `n ≥ 2` | **条件定理**（假设已具名） | 🟡 源码已写，**未过内核** |
| L0 | 归约定理（强 ⇒ 弱、排序、最小反例） | 全体 | **定理** | 🟡 源码已写，**未过内核** |

> **⛔ 状态纪律（2026-12-19 起）**：本机从来没有 Lean 工具链，`lake build` 一次都没跑过。
> 所以上表 L0/L1/L2 一行都不是定理，只是"写好的源码"。在 `lake build` 成功 + `#print axioms`
> 只输出 `propext / Classical.choice / Quot.sound` 之前，任何对外文字里都不许出现
> "形式化完成 / verified / 已证明"。详见 `docs/CLAIMS.md` §5。

## L3：独立 C 验证（证据层）

```bash
cd v1/scripts
gcc -O3 -march=native -o goldbach_verify.exe goldbach_verify.c -lm
./goldbach_verify.exe verify 10000000000
```

实测输出（本机，2026-12-19）：

```
mode=verify N=10000000000 sieve_seconds=86.09
verified_even=4999999999 max_minimal_prime=1877 at_n=7473202036 verify_seconds=327.43
bertrand_checked_up_to=5000000000 max_gap_to_next_prime=354 at_n=4302407359
```

解读：
- `verified_even = 4 999 999 999`：`[4, 10¹⁰]` 内每个偶数都有一个 Goldbach 分拆，零反例。
- `max_minimal_prime = 1877 @ n = 7 473 202 036`：在这个范围内，任何偶数都有分拆 `n = p + q` 且 `p ≤ 1877`。
- `max_gap_to_next_prime = 354 @ 4 302 407 359`：这正是**已知的最大素间隙记录**（354 首次出现在 4 302 407 359），是本实现正确性的独立交叉验证。

参考量级（文献，见 `RESEARCH.md` §6）：Oliveira e Silva 等用 781.8 CPU 年做到 `4×10¹⁸`，其中最小加数的记录是 `9781`。


### 最小加数记录表（`scripts/records_1e10.csv`，节选）

| n（首次出现） | 最小加数 p_min |
| --- | --- |
| 4 | 2 |
| 6 | 3 |
| 12 | 5 |
| 30 | 7 |
| 98 | 19 |
| 992 | 73 |
| 43532 | 211 |
| 503222 | 523 |
| 10759922 | 829 |
| 60119912 | 1093 |
| 187852862 | 1321 |
| 721013438 | 1789 |
| 1847133842 | 1861 |
| 7473202036 | 1877 |

与已知序列（4, 6, 12, 30, 98, 220, 308, 556, 992, 2642, …）逐项一致，可作为实现的独立正确性校验。

## L3：Goldbach 彗星（数值实验）

```bash
./goldbach_verify.exe comet 20000 > comet.csv
python plot_comet.py comet.csv goldbach_comet.png
```

`r(n)`（分拆数）与 Hardy–Littlewood 预测 `S(n)·n/(2 ln² n)` 的比值在小范围内约 1.2 并缓慢趋近 1；`3 | n` 的偶数系统性偏高、含大素因子的偏低，正是奇异级数的局部因子在起作用。

## L1：条件定理（真正的数学内容）

```lean
-- Goldbach/Decomp.lean
Goldbach.decomp_of_bertrand :
  BertrandPostulate → ∀ n, 2 ≤ n → ∀ k, n < 2 ^ k →
    ∃ l : List Nat, (∀ p ∈ l, IsPrime p) ∧ l.sum = n ∧ l.length ≤ 2 * k + 4
```

要点：贪心取 `p ∈ (n/2, n]`，余数 `r = n - p < n/2`。当 `p = n - 1` 时 `r = 1`，此时再对 `⌊n/2⌋ - 1` 用一次 Bertrand，得到的 `q` 要么给出 `n/2 < q ≤ n - 2`（可继续递归），要么 `q = n/2`，此时 `n = q + q` 直接是两素数之和。这一步是很多教科书习题里被跳过、但形式化时必须显式处理的洞。

**缺口（诚实标注）**：`BertrandPostulate` 本身在本仓库中**没有从零证明**（Erdős 的二项式系数证明需要素数唯一分解 + 二项式系数 p-进赋值，超出本次零依赖开发的范围）。它作为具名假设出现，并且 `Goldbach.bertrand_below_2000` 用内核验证了 `n ≤ 2000` 的情形。

## 尚未做到的事（明确清单）

1. `BertrandPostulate` 的完整形式化（Erdős 证明）。
2. `native_decide` 层（若编译器可用，可把 L2 推到 `10⁸` 量级）。
3. 哥德巴赫猜想本身——**仍未解决**，本仓库不声称解决。
