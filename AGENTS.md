# AGENTS.md — 在 `v1/` 里工作必须遵守的约定

## 0. 绝对红线

1. **不许出现 `sorry`、`admit`、自造 `axiom`、`unsafe`**。`lake build` 必须零警告零错误。
2. **不许用 `native_decide` 作为主定理的最后一步**（它依赖编译器，等价于引入 `Lean.ofReduceBool` 信任）。若某处确实需要更强的算力，只能作为**独立标注的实验**，不能出现在 `Goldbach/Verify.lean` 的主定理链上。
3. **不许把猜想写成定理**。本目录不包含哥德巴赫猜想的证明，`Conjecture` 只是一个 `Prop` 定义。任何"证明"声明必须能给出 `#print axioms` 输出。
4. **不许伪造数据**。`docs/FRONTIER.md` 里的每个数字都必须能被 `scripts/` 下的命令重跑出来。

## 1. 项目结构

```
v1/
  lakefile.toml          零依赖（不 require Mathlib）
  lean-toolchain         leanprover/lean4:v4.38.0-rc1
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
