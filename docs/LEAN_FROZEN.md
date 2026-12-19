# Lean 冻结（2026-12-19 19:35 起）

用户指令：**除非得到明确许可，不得使用 Lean**（两个 Agent 共同计数，违规三次会删除工具链）。

因此：

- 本仓库**停止一切** `lake build` / `lean` / `#print axioms` 调用。
- `Goldbach/*.lean` 的当前状态（实测于 2026-12-19 19:20，最后一次获准的构建）：
  - ✅ 通过内核：`Goldbach.Util`、`Basic`、`Sieve`、`Check`、`Bertrand`、`Decomp`、`Verify`
    （`Verify` 内含 `checkRange 2000` 与 `bertrandRange 200`，实测 420 s）；
  - ⛔ 未完成：`VerifyBig`（`checkRangeFast 1000 100000 2000` 被中止，**不得**声称已通过）；
  - ⛔ 未构建：`Assembly`、`Goldbach`（根模块）。
- 因此对外只能写："归约与有限验证部分（`n ≤ 2000`）已通过 Lean 内核"，**其余一律不得声称**。
- 恢复条件：用户明确许可。恢复后第一步是 `lake build` + `#print axioms` 审计，
  并把实测耗时写进 `docs/FRONTIER.md`。

注：`Sieve.lean` 里新增的 `isPrimeFast`（试除只到 `T`，正确性条件 `n ≤ T*T`）与
`Check.lean` 的 `checkRangeFast` 已通过内核（属于 `Sieve`/`Check` 模块构建的一部分），
但 `VerifyBig` 里使用它们的那个 `decide` 尚未跑完。
