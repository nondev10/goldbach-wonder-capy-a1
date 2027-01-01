# GoldbachWonder / v1 — 哥德巴赫猜想：零依赖 Lean 4 形式化 + 计算验证阶梯

> **这个仓库不含哥德巴赫猜想的证明。** 该猜想至今（2026-12）仍未解决。
> 本仓库交付的是：能通过 Lean 内核检验的、关于该猜想**能证明的部分**，
> 以及一条能复现的数值验证阶梯。详见 `docs/RESEARCH.md`（方法全谱与结构障碍）
> 与 `docs/FRONTIER.md`（已验证到哪一步）。

## 一眼看完

| 内容 | 位置 | 状态 |
| --- | --- | --- |
| 命题、归约、"强 ⇒ 弱"、最小反例 | `Goldbach/Basic.lean` | 机器验证 |
| 素数判定（试除）+ 正确性证明 | `Goldbach/Sieve.lean` | 机器验证 |
| Goldbach 检查器 + soundness | `Goldbach/Check.lean` | 机器验证 |
| Bertrand 公设（具名假设）+ 内核验证区间 | `Goldbach/Bertrand.lean` | 机器验证 |
| **Bertrand ⇒ 每个 n < 2ᵏ 是 ≤ 2k+4 个素数之和** | `Goldbach/Decomp.lean` | 机器验证（条件于 Bertrand） |
| 内核跑出的具体区间 | `Goldbach/Verify.lean` | 机器验证 |
| 独立 C 验证器（到 10¹⁰） | `scripts/goldbach_verify.c` | 证据（非证明） |
| Goldbach 彗星图 / HL 预测对比 | `scripts/plot_comet.py` | 数值实验 |

## 理论主稿（Markdown，2026-12 起）

| 文件 | 内容 |
| --- | --- |
| `paper/STAGE1.md` | 阶段论文：奇异级数、拱项展开、六道墙、条件前沿、缺失量 $F$ 的完整画像（含"常数缺口"） |
| `paper/NOTES.md` | 手稿（随手记，编号 §1–§6） |
| `paper/ATTACKS.md` | 攻击日志 A1–A38（每条都有定量死点）|
| `paper/ROUTES.md` | 路线表（还活着的路线 + 已写死清单） |
| `docs/CLAIMS.md` | 命题台账（PROVED / CITED / NUMERICAL / OPEN） |
| `paper/CORE.md` | 8 条自足证明的命题（含依赖图） |
| `paper/CONDITIONAL.md` | 条件证明（2026-12-31）：(Q$_\Theta$) 引理、Abel 引理、单假设 (B) ⟹ CBG、§9 加权 BV、§11 (C) ⟹ CBG |
| `paper/DISTANCE.md`, `paper/STATUS_2026-12-31.md` | 离哥猜的距离（定量表） |
| `paper/ROUND15_REPORT.md` | 第十五轮（纸笔）报告：含 6.21 撤回与 §7 两处更正 |
| `paper/MANUSCRIPT.md` | **综合手稿**（2027-01-01）：更正后的自足版 §1–§6 |
| `paper/LWW_S4_PLAN.md` | LWW §4 在 $h=-N$ 的复算清单（唯一缺口的形状） |
| `paper/OBSERVATIONS.md` | **数值观察记录**（O1–O3；(H1) 假设；观察-猜想） |
| `paper/STATE.md` | 蕴含图：CBG 的等价、已证命题表、条件定理表、定量距离、路线表 |
| `paper/HL_AUDIT.md` | Huang–Li（arXiv:2005.03811）Thm 1.1 的证明骨架核对 |
| `paper/LWW_AUDIT.md` | Lü–Wang–Wu（arXiv:2610.20242）骨架核对；**Quasi-RH ⟹ CBG** 的条件链 |
| `paper/DISTANCE.md` | 离哥猜多远的量化总表（每条路线：已知最强 / 目标 / 差多少） |
| `paper/CONDITIONAL.md` | 条件证明（2026-12-31）：Abel 引理、(Q$_\Theta$) 引理（已证）、Quasi-RH ⟹ CBG 的链与其唯一缺口 |

## 设计原则（为什么这样做）

1. **零依赖**：`lakefile.toml` 里没有任何 `require`，不 import Mathlib，也不 import 任何第三方 Goldbach 开发。整库 `lake build` 秒级完成，任何人可以独立复核。
2. **内核说话**：大范围验证不是靠外部证书，而是把检查器写成 Lean 函数、**证明它相对于数学定义是正确的**，然后让 `decide` 在内核里跑。不使用 `native_decide`、不用 `sorry`、不引入公理。
3. **假设具名**：凡是没证的东西（如 Bertrand）都写成显式 `Prop` 假设，定理的形式化陈述里能一眼看到。

## 复现

```bash
export ELAN_HOME="D:\\lean\\elan"     # 见 docs/TOOLING.md
cd v1
lake build
```

数值阶梯：

```bash
cd scripts
gcc -O3 -march=native -o goldbach_verify.exe goldbach_verify.c -lm
./goldbach_verify.exe verify 1000000000     # 约 45 s
./goldbach_verify.exe verify 10000000000    # 约 7 min（需 ~640 MB 内存）
./goldbach_verify.exe comet 20000 > comet.csv && python plot_comet.py comet.csv goldbach_comet.png
```

## 与邻居 v2 的分工

见 `ROUTE.md`：v1 走"零依赖 + 内核计算 + 初等归约"，v2 若走 Mathlib / Helfgott / Chen / GRH 路线，两者互补而不重叠。

## 目录

```
Goldbach*.lean, Goldbach/     Lean 库
docs/RESEARCH.md              文献与方法综述（含结构障碍分析）
docs/FRONTIER.md              已验证阶梯（可复现命令 + 实测数字）
docs/TOOLING.md               本机工具链安装记录与坑
ROUTE.md                      与 v2 的路线区分
AGENTS.md                     在本目录工作的硬性规则
HANDOVER.md                   交接说明
scripts/                      独立 C 验证器、下载器、绘图
```
