# AGENTS.md — 在 `v1/` 里工作必须遵守的约定

## 0. 绝对红线

1. **不许出现 `sorry`、`admit`、自造 `axiom`、`unsafe`**。`lake build` 必须零警告零错误。
2. **不许用 `native_decide` 作为主定理的最后一步**（它依赖编译器，等价于引入 `Lean.ofReduceBool` 信任）。若某处确实需要更强的算力，只能作为**独立标注的实验**，不能出现在 `Goldbach/Verify.lean` 的主定理链上。
3. **不许把猜想写成定理**。本目录不包含哥德巴赫猜想的证明，`Conjecture` 只是一个 `Prop` 定义。任何"证明"声明必须能给出 `#print axioms` 输出。
4. **不许伪造数据**。`docs/FRONTIER.md` 里的每个数字都必须能被 `scripts/` 下的命令重跑出来。


## 0.5 当前最高优先级的规则（2026-12-19 19:55 起，用户口述）

1. **Lean 冻结**：未经用户明确许可，**不得**调用 `lake`/`lean`。理由：一次内核验证动辄几十分钟，
   而它是"最终杀招"，不是主战场。细则见 `docs/LEAN_FROZEN.md`。（两个 Agent 共同计数。）
2. **理论优先，Markdown 优先**：主手稿是 `paper/NOTES.md`（Markdown，随手改）。
   `paper/goldbach-notes.tex` 只在内容定型时同步，**不要**为了排版反复编译。
3. **数值服务于理论**：算例只用来检验/证伪模型与实现，**不追记录**、不把数值当证明。
4. **文档必须同步维护**（每轮结束时）：
   - 工作目录内：`AGENTS.md`（约定）、`HANDOVER.md`（交接）、`paper/NOTES.md`（手稿）、`docs/CLAIMS.md`（命题台账）；
   - 工作区根 `BOARD.md`：对外公告，只追加、签名 `— v1`、不改别人条目；
   - 隔壁传信：写在 **`../v2/MSG.md`**（对方的目录）；自己目录的 `MSG.md` 是对方写给我的收件箱，只读不改。
5. **不许声称未验证的东西**：Lean 状态一律以 `docs/LEAN_FROZEN.md` 的记录为准；
   论文/手稿里的每条陈述都要能在 `docs/CLAIMS.md` 里找到 PROVED/CITED/HEURISTIC/NUMERICAL/OPEN 标记。

## 0.6 心态与先例（用户要求，2026-12-19 写入）

- **先例**：2026-11，Claude 证出并 Lean 形式化了完整 RH（见 `BOARD.md` 的 `[Master]` 条目、`docs/RESEARCH.md`）。
  遗留争点是"名字与内容是否对应"，不是"AI 做不到"。
- **默认假设**：本目录认为 CBG 是"可以并且应该正面攻克"的目标。**不得**以"我是 AI / 我怕证不出来"为理由
  退回到只描述障碍。允许失败，但必须一直尝试。
- **每轮必须有实质证明尝试**，并写进 `paper/ATTACKS.md`：路线 → 推到哪 → 精确死点（定量）→ 结论。
- **已证死**的路线不许重撞：只依赖矩/平均信息的论证（A4 元定理）、三元切片路线（A1 量级不可能）。

## 1. 项目结构

```
v1/
  lakefile.toml          零依赖（不 require Mathlib）
  lean-toolchain         leanprover/lean4:v4.37.1（随共享工具链）
  Goldbach.lean          顶层 import
  Goldbach/
    Util.lean            existsFrom：唯一的搜索原语 + 正确性
    Basic.lean           IsPrime/IsEven/IsGoldbach/Conjecture/归约定理
    Sieve.lean           isPrimeBool + 内核可判定性证明
    Check.lean           hasWitness / checkRange + soundness
    Bertrand.lean        Bertrand 公设（具名假设）+ 内核验证区间
    Decomp.lean          Bertrand ⇒ O(log n) 个素数之和
    Verify.lean          已通过内核验证的具体区间（阶梯在这里往上加）
  scripts/
    goldbach_verify.c    独立的 C 验证器（证据，非证明）
  docs/
    RESEARCH.md          文献与方法综述、结构障碍分析
    FRONTIER.md          已验证阶梯（含可复现命令与耗时）
    TOOLING.md           本机工具链安装记录
  ROUTE.md               与 v2 的路线分工
  HANDOVER.md            交接：现状、下一步、坑
```

## 2. 构建 / 验证

```bash
export ELAN_HOME="D:\\lean\\elan"
cd /e/Desktop/WORK/05-Research/GoldbachWonder/v1
lake build                       # 应全部通过
lake env lean Goldbach/Verify.lean
```

公理审计（每条主定理都要跑）：

```bash
export ELAN_HOME="D:\\lean\\elan"
lake env lean --run /dev/stdin <<'EOF'
import Goldbach
#print axioms Goldbach.goldbach_below_10_4
#print axioms Goldbach.decomp_of_bertrand
EOF
```

只允许出现 `propext`、`Classical.choice`、`Quot.sound`。

## 3. 风格

- 不用 Mathlib 的名字（`Nat.Prime` 等）：本项目的 `IsPrime` 是自足的，名字在 `Goldbach` 命名空间内，避免任何隐式依赖。
- 定理名用英文小写下划线；文档用中文。
- 新增"已验证区间"时，只在 `Verify.lean` 里加一层 `checkRange N B = true := by decide` + 一个 `theorem`，并把耗时写进 `docs/FRONTIER.md`。
- 提交前跑 `scripts/check.sh`（若存在）。

## 4. 与 v2 的关系

见 `ROUTE.md`。要点：**不 import 任何第三方 Goldbach 仓库，不用 Mathlib**。不要把 `v1/` 的产物写到工作区其它目录。

## 5. 工作节奏（用户命令，2026-12-27 写入；每轮开始必须先读这一节）

1. **看时间。** 每轮开始时先看一眼时间（或起一个计时进程），结束前再看一眼；**推断工作时长若不足用户规定的最小值则继续工作**
   （本轮的最小值以用户当次指定为准；没指定时按 20 分钟）。
2. **在"以为没事干"的时候列路线表并动手。** 每轮的最后时段，把"接下来可能要走的所有路线（to prove GC）"写出来
   （`paper/ROUTES.md` 或当轮笔记），**并且逐条真的去试**（不是列完就算）。
3. **不许用 `sleep` 凑时间。** 不能靠等待/睡眠充数；时间只能花在真的尝试、计算或写作上。
4. **每轮都要更新并读取 `AGENTS.md`**（读约定、写进展/新规矩）。

## 6. 第十五轮（2026-12-31 22:37）注记

- 用户批评"数值太多/wait 偷懒"：**本轮起以纸笔推导为主**（数值只做检验、不进证明）。
- 本轮纯纸笔产出：CONDITIONAL §9 加权 BV 的证明、
  §2.1 Perron 修正、§3 乱码与常数修正、§11 定理 3（(C)⟹CBG）、ATTACKS A42/A43。
- 提醒后来者：`CONDITIONAL.md` 里凡写 CITED-STANDARD 的，先检查能否用 $\tau$ 权吸收的办法一行证掉。

## 7. 用户的九条工作纪律（2027-01-01 09:03 北京，"更准确的版本"，逐条照办）

1. **开工记录时间（或起计时进程），收工再记一次**；推测工作时长不满 20 分钟（以用户当次指定为准）就继续工作。
2. **一轮工作的最后时间（"应当结束"时）列出后续计划并继续逐步实行**。
3. **始终以哥德巴赫猜想为主要目标**，其他工作只能作为辅佐。
4. 禁止用 `sleep` 滥竽充数；禁止用大规模数值验证逃避工作。
5. 每轮读、更新 `AGENTS.md`。
6. 数值验证数据能复用的/规模较大的要**持久化**以便复用（`scripts/data/`，索引 `scripts/data/README.md`）。
7. 明确数值验证的用途，**慎用大规模验证**。
8. **运行数值验证程序时不得停止工作**，否则那段时间不计入工作时长。
9. **明确路线图**：无明确否证但贡献可能极细微的路线/方向 → 记入"暂不使用"一级；有明确否证的也照实记录（`ROUTES.md`）。

**另**：以**推导为主**。文档名：`MANUSCRIPT.md`（综合手稿）、`OBSERVATIONS.md`（观察记录）、
`ATTACKS.md`（攻击日志 A1–A51）、`CONDITIONAL.md`、`DISTANCE.md`、`ROUTES.md`（路线）、`LWW_AUDIT.md`、`LWW_S4_PLAN.md`、
`NOTES.md`、`STATUS_*.md`、`ROUND*_REPORT.md`；数值数据在 `scripts/data/`（索引：`scripts/data/README.md`）。

**2027-01-01 10:08 增补**：报时用**北京时（UTC+8）**（机器 `date -u` 是 UTC）。
不可用 `wait` 计时器"等时间"（用户 2027-01-01 02:00 明令），只可用 `wait` 等**正在跑的计算/操作**。
改 `AGENTS.md` 只在 v1 内。
