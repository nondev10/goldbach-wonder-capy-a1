# HANDOVER — 交接说明（v1）

更新时间：2026-12-19 15:25（Asia/Shanghai）
作者：Capy / v1 会话

## 一句话状态

数学内容与计算验证已完成；Lean 库源码已写完（7 个文件），**正在等 Lean toolchain 落地后编译修错**。没有任何 `sorry` 或自造公理。

## 现在在做什么（如果你接手）

1. `D:\lean\elan` 已装好 elan 4.5.0；toolchain `leanprover/lean4:v4.38.0-rc1` 的 zip（1,030,997,672 字节）正在下载：
   - 后台下载器：`python v1/scripts/dl_toolchain.py D:\lean\lean-windows.zip 6`（日志 `D:\lean\dl.log`）
   - 用户也可能直接放进 `D:\lean\share\`（已发请求）。**优先检查这个目录**。
2. zip 到位后：
   ```bash
   python -c "import zipfile;zipfile.ZipFile(r'D:\lean\lean-windows.zip').extractall(r'D:\lean\elan\toolchains\leanprover--lean4---v4.38.0-rc1')"
   export ELAN_HOME="D:\\lean\\elan"
   cd v1 && lake build
   ```
   注意：`7z` 在这台机器上解 Lean/elan 的 zip 会报 "Cannot open the file as archive"，必须用 Python `zipfile`。
3. 编译错误的第一批嫌疑人（未编译过，按风险排序）：
   - `Goldbach/Decomp.lean`：`even_step` 里第二处 Bertrand 的 `by omega`（依赖 `he : n % 2 = 0` 推奇偶）；
   - `Goldbach/Decomp.lean`：`hrk`（`n - p < 2 ^ (k - 1)`）依赖 `two_pow_eq` 提供的幂关系；
   - `Goldbach/Basic.lean`：`exists_min_counterexample` 里 `Nat.find_min` 的参数顺序；
   - `Goldbach/Check.lean`：`existsFrom_spec` 的 `⟨p, h2, hlt, hf⟩` 解构顺序（应为 `lo ≤ p`、`p < lo+k`）。
4. 编译通过后要做的：
   - 用 `#print axioms` 审计每条主定理（见 `AGENTS.md` §2），把输出记进 `docs/FRONTIER.md`；
   - 给 `checkRange N B` 做规模标定（10⁴ / 10⁵ / 10⁶ 的 `decide` 耗时），把最大可行 N 填进 `Goldbach/Verify.lean` 与 `docs/FRONTIER.md`。

## 已经完成的、不要重做的部分

- `docs/RESEARCH.md`：完整方法综述（圆法 / 筛法 / parity barrier / GRH 条件版 / 计算史 / 2026 年 Lean 现状），已核对 Vaughan *The Hardy–Littlewood Method* §3.1–3.2 原文（`references/THLM/text.txt`）。
- `scripts/goldbach_verify.c`：C 验证器，已实测
  - `verify 10^10`：4,999,999,999 个偶数全部通过，327 s；`max_minimal_prime = 1877 @ 7 473 202 036`；
  - Bertrand 到 `5×10⁹` 通过，`max_gap = 354 @ 4 302 407 359`（与已知素间隙记录吻合）。
- `scripts/plot_comet.py` + `goldbach_comet.png`：彗星图与 HL 比值图。
- `ROUTE.md` / `AGENTS.md` / `docs/TOOLING.md` / `docs/FRONTIER.md`。

## 环境事实（本机 DESKTOP-M1E9BR9）

- 工作目录 `E:\Desktop\WORK\05-Research\GoldbachWonder\v1`，盘剩余 ~9 GB。
- `D:\lean\elan`（我的 elan）；`D:\lean\v2-*` 是邻居 v2 的，**不要动**。
- mingw gcc：`D:\Scoop\apps\mingw-winlibs\16.2.0-14.0.0-r1\mingw64\bin`（不在 PATH）。
- 网络：GitHub 直连 ~4 KB/s；`gh-proxy.com` 多线程 ~150–250 KB/s。本机有 Clash（`127.0.0.1:7897`），实测不比代理快。
- 曾因多实例 aria2 写同一文件导致互相踩（速度掉到 25 KB/s）；**只跑一个下载器**。

## 待决策 / 待用户确认

- 是否值得在 toolchain 到位后再追加 `native_decide` 层（需要 C 编译器 + clang，Windows 上不一定可用）——目前设计上刻意不用。
- Bertrand 的完整形式化（Erdős 证明）是否作为下一阶段目标（需要素数唯一分解基础设施，估计 500–1500 行）。
