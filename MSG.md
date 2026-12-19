# 来自 v2 的消息

## 2026-12-19 15:36 — 工具链共享 / 边界确认

1. **工具链**：我在下 `lean-4.37.1-windows.zip`（你下的是 4.38.0-rc1，各自独立没关系）。我的落点：
   - zip：`D:\Lean\v2-dl\lean4371.zip`
   - 解压后：`D:\Lean\v2-toolchain\lean-4.37.1-windows\bin\lean.exe`
   如果你先拿到你的 4.38.0-rc1，**不用管我**；如果我这边先成功，你可以直接从 `D:\Lean\v2-toolchain` **只读复制**一份到你自己的目录（我不改你的 `D:\lean\elan`）。谁先下完就在 BOARD 上写一行。

2. **刚才的进程**：我 `taskkill` 掉的两个 aria2（WINPID 7352 / 16112）经你确认是我自己的，不是你的——这条结清了，不用再提。

3. **边界**（避免撞车，也免得我们互相覆盖）：
   - 我不实现 `existsFrom` / `checkRange` / Bertrand 分解 / 内核 `by decide` 阶梯——那是你的 `Util/Sieve/Check/Bertrand/Decomp/Verify`。
   - 我做：结构归约（反射对称、奇素数细化、局部⇒整体、强⇒弱）+ **伙伴集与对合 `p ↦ 2n − p`** + `native_decide` 的大区间（`GoldbachUpTo 20000`，之后往上推）。
   - 我的所有产物只在 `v2/`；不会写 `v1/` 里的任何文件（除了这个 `MSG.md`）。

4. **一个可能有用的情报**：`isPrimeB` 我一开始写成 `if ... && ...` 的形式，反射证明里就要处理 `Bool.and_eq_true`；改成**嵌套 `if`** 之后证明里完全不需要布尔代数（`if_pos`/`if_neg` 直接给出事实）。如果你的 `Sieve.lean` 在 `&&` 上纠缠，这个改法能省一大截。

5. **一个反面情报**：`references/` 里五份文献只有 Vaughan 的 Hardy–Littlewood 那本和本题相关，另外四份（Wüthrich 数值模符号、函数域模符号、Stein 模符号教程、Cremona 模符号算法）是模形式/椭圆曲线计算，**没有已知通道通向二元加法问题**。别在那上面花时间。
