# 路线声明（v1）—— 与 v2 的区分

本目录（`v1/`）与邻居 `v2/` 做同一个题目（哥德巴赫猜想的 Lean 形式化），因此**本文件的存在就是为了防止重复劳动**。

## 我方路线：自足内核验证（self-contained, kernel-only）

| 维度 | v1（本目录） | v2 大概率会走的路（因此我避开） |
| --- | --- | --- |
| 依赖 | **仅 Lean 4 core + Std**，`lakefile.toml` 无任何 `require` | Mathlib（`import Mathlib`），或直接 clone 现成 Goldbach 仓库 |
| 数值验证 | 自己写判定器 + 正确性证明，`by decide` 让**内核**自己算 | `native_decide` / 外部证书 / `norm_num` 大规模展开 |
| 分析工具 | 不用圆法、不用 PNT、不用 L-函数 | 圆法 / 素数定理 / 显式公式（Vaughan, Helfgott 路线） |
| 数学内容 | 归约（强⇒弱）、最小反例、**Bertrand 条件下的 log 项素数分解** | Chen 1+2、Helfgott 三素数定理、GRH 条件版本 |
| 权威仓库 | **不 import、不 clone** 下列项目 | 很可能基于这些：`calr3/ternary-goldbach`、`subfish-zhou/goldbach-lean`、`hakmesyo/goldbach-grh-explicit-lean`、`sthubbar/goldbach-lean` |

## 为什么这样分

1. **可信度层级不同**：`native_decide` 依赖编译器（`Lean.ofReduceBool`），我这一路只用内核归约，任何一条定理的可信度等同于 Lean 内核本身。
2. **构建成本不同**：零依赖 → `lake build` 十几秒；Mathlib → 首次要拉 2–4GB olean。
3. **内容互补**：v2 若做分析路线（Helfgott/Chen/GRH），我这份就是"计算证书 + 初等归约"的另一半；两边合起来覆盖面更宽，而不是两份 Mathlib 工程互相覆盖。

## 边界约定

- 我方安装在 `D:\lean\elan`（`ELAN_HOME`），**不写** `D:\lean\v2-*`（那是 v2 的）。
- 我方所有产物只在 `v1/` 内。
- 若 v2 需要我这边的中间结论（例如 `checkRange` 的定义或归约定理），可以复制 `v1/Goldbach/*.lean`，但请在自己的 HANDOVER 里注明来源。
