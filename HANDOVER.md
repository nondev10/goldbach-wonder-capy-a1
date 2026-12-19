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

## 2026-12-19 16:30 更新：论文定稿 + 命题台账

- `paper/goldbach-notes.tex/.pdf`（11 页）已修好**有序/无序约定**：全文 `r(n)` 统一为无序
  （`p ≤ q`），`(HL)` 与 Prop 3.1–3.9 的 `𝔖(n)n/(2ln²n)` 因此自洽；`Thm 3.4` 的
  `A(X)=1+#{p≤q odd, p+q≤X}`，其序 `≍ X²/log²X` 不变，模型常数为**无序 1/4 / 有序 1/2**
  （Remark 3.5 两串数分别趋向这两个常数）。`docs/goldbach-notes.pdf` 已同步。
- 新增 **`docs/CLAIMS.md`：命题台账**。逐条登记论文里每个编号陈述的状态
  （PROVED / CITED / HEURISTIC / NUMERICAL / OPEN）与每个 Lean 定理的编译状态。
  **规矩**：`lake build` 成功之前，Lean 一栏一律 UNCOMPILED，对外不许写"已形式化"。
  新写任何段落前先来这里核对措辞。
- 工具链：v2 的 `aria2` 正在下 `D:\lean2-dl\lean4371.zip`（16:22 时 991 MB / ~1 GB，
  接近完成）。**不要另起下载器**。落地后由用户清 `D:\lean` 并把 zip 放到 `D:\lean\`
  根目录，我们再释放；届时 elan（2.6 MB）需重装到新的 `ELAN_HOME`。

## 2026-12-19 16:45 更新（理论增量，全部已提交）

这一轮不碰工具链（用户自己在下载，**不要再起任何下载器、不要再问**），只做推导：

1. **`Thm 3.8` 精确 Laplace 变换**：对任意实数 t，
   `lim (2/X)Σ_{2|n≤X} 𝔖(n)^t = (2Π₂)^t ∏_{p>2}(1 + ((p−1)^t−(p−2)^t)/(p(p−2)^t))`。
   t=1 精确给出 2（即 Cor 3.2 的特例），t=2 给 4.601923，t=3 给 12.065891。
2. **`Cor 3.9` 精确极限律**：`log(𝔖(n)/(2Π₂)) ⇒ Σ_p Y_p`，`Y_p` 独立、以概率 1/p 取 `log((p−1)/(p−2))`。
   累积量 `κ₁=0.3484251, κ₂=0.1261995, κ₃=0.0276328, κ₄=−0.0170104`。因为 `Σℓ_p²/p < ∞`，
   **方差收敛 ⇒ 没有高斯极限**。
3. **`Remark 3.10` 撤回"对数正态"**（这是这一轮最重要的更正，写在 `docs/CLAIMS.md` §7 里当教训）：
   同均值同方差的对数正态给 `E[𝔖²]=4.538034`，精确律给 `4.601923`；实测（偶数 `n≤2·10⁶`）
   `E[f]=1.514775, E[f²]=2.639801, E[f³]=5.241965`，与精确值一致到 `6e-5`。
4. **`Prop 5.1` + `Remark 5.2`**：奇偶障碍的定量版——上界筛**可证** `r(n) ≤ C𝔖(n)n/log²n`，
   缺的是**下界**；"主项大小"已被钉死，"误差项的符号"才是洞。
5. **`Prop 3.11` + `Remark 3.12`**：彗星天花板位置由纯乘性给出（`D(n)=∏_{p|n}(p−1)/(p−2)` 在
   偶数 `n≤10⁷` 的最大值取在 `n=9 699 690`，`D=4.380749`，模型高度 `Π₂D=2.8920`），
   实测顶射线 `3.3134` 在同一 `n`，即模型高度的 `1.146` 倍（与平均超额 1.156 同源）。
6. 新脚本：`scripts/moments.py`（精确矩/累积量 + 实测对照）、`scripts/comet_ray.py`（天花板）。
   论文现在 13 页；`docs/CLAIMS.md` 是唯一的措辞口径表。

**下一步（工具链到位后）**：`lake build` → `#print axioms` → 标定 `checkRange` 规模 →
把 `docs/FRONTIER.md` 的 🟡 改成 ✅ 并附实测耗时。**在此之前一个字都不许改。**

## 2026-12-19 17:05 更新（第二轮理论增量）

在上一轮基础上又加了四块，论文 13 → 16 页：

1. **`Thm 2.9` 二分定理**：`k≥3` 时 `∏_{p>2}α_p(n)` 被两个绝对常数夹住（`k=3`：`[0.6601618, 1.1504808]`），
   `k=2` 时 `p|n` 的偏离是 `1/(p−2)`、其和发散 ⇒ 无界，`𝔖₂(2∏_{p≤y}p) ∼ 3.5621448·log log y`。
   这才是"为什么两个加数特殊"的可证版本。
2. **`Thm 2.11` + `Cor 2.12`**：任意加数的精确 Laplace 变换
   `M_k(t)=∏_{p>2}[(1−1/p)a_p^t+(1/p)b_p^t]`，`M_k(1)=1`；涨落随 `k` 几何塌缩
   （log 标准差 `0.355, 0.194, 0.086, 0.045, 0.022`，`k=2..6`）。
3. **`Prop 5.3` + `Rem 5.4`**：`Σ_{2|n≤X}R(n)² ≪ X³/log⁴X`（加法能量 + 上界筛 + Cauchy–Schwarz），
   顺带给出"正比例偶数有表示"。这就是"`L²` 免费、`L^∞` 要命"的定量版。
4. **§2.2 三元模型实测**：`𝔖₃(n)=2∏_{p>2}α_p(n)` 的形状被三位数验证
   （`n=999999` vs `n=1000001` 的计数比 1.5826，局部因子预测 1.5802），绝对归一化带同源次级项
   `1+c₃/ln n`，`c₃≈5.8–6.8`（二元 `c₂≈2.6`）。
5. **修补**：`Thm 2.7` 的证明原来用了"独立局部因子"启发式，已换成乘性函数均值恒等式；
   新增 `Remark 2.7` 明确声明对 `k≥3` 的**绝对归一化不作断言**。

新脚本：`scripts/ternary_check.py`（三元素数计数，含 `n≈10⁴`、`10⁵` 的精确值）。

**给接手者的提醒**：`\` 在写 LaTeX 表格行尾时经常被消息层吃掉一个，导致
`Misplaced 
oalign`；写表格后务必 `cat -A` 检查行尾是否为两个反斜杠。

## 2026-12-19 19:40 —— 用户指令：Lean 冻结（重要）

用户明确要求：**除非得到许可，不得使用 Lean**（"一跑半天没了"、"Lean 是最终杀招，不是主战场"）。
两个 Agent 共同计数，违规三次会删工具链。详见 `docs/LEAN_FROZEN.md`。

- 已实测过的内核状态（最后一次获准的构建，19:20）：`Util/Basic/Sieve/Check/Bertrand/Decomp/Verify`
  通过；`VerifyBig` 未完成、`Assembly` 未构建。**不得**在这些之外做任何声称。
- `Sieve.lean` 新增 `isPrimeFast`（试除到 `T`，条件 `n ≤ T*T`）与 `Check.lean` 的 `checkRangeFast`，
  它们本身通过了内核；但这不是现在要做的事——**理论优先**。
- 恢复 Lean 的条件：用户明确许可。

## 理论增量（19:40）：涨落的几何律被证到精确常数

新增 `Prop`（论文 §2.1 后）：`κ₂^{(k)} = 2·4^{-k}(1+O(4^{-k}))`，
即 `sd(log 𝔖_k^{odd}) = √2·2^{-k}(1+O(4^{-k}))`——每多一个加数，对数尺度上的涨落正好除以 2，
主导项来自单个素数 `p=3`。实测比值（k=2..10）：
1.0096, 1.2066, 0.9537, 1.0356, 0.9854, 1.0081, 0.9962, 1.0020, 0.9990。
论文 16 页。

## 交接速览（2026-12-19 20:00，本文件从这里读起来最省时间）

### 现在的工作模式（用户定的，别改）
- **手稿 = `paper/NOTES.md`（Markdown）**。改理论就改它；`paper/goldbach-notes.tex` 只在定稿时同步，
  不要为了排版反复编译（用户明确说过"不想再看编译出错"）。
- **Lean 冻结**（`docs/LEAN_FROZEN.md`）：未经许可不调用。
- **数值只服务理论**：检验/证伪模型即可，不追记录。
- 协作文件：根 `BOARD.md`（公告，签名追加）、`../v2/MSG.md`（写给隔壁）、`MSG.md`（隔壁写给我，只读）。

### 已经做完、不要重做的（理论侧，全部在 `paper/NOTES.md` + `docs/CLAIMS.md`）
1. 归约：CBG⇒TBG；受限三元表述；最小反例；Bertrand 链 $O(\log n)$（含 $n-1$ 陷阱）；间隙链 $\log\log n$ 与 $O(\log^*n)$。
2. 奇异级数：$\mathfrak{P}_2C_f=1$ ⇒ 偶数上均值恰为 2；**任意实数 $t$ 的精确 Laplace 变换**；
   **$k$ 加数的 $M_k(t)$ 与 $M_k(1)=1$**；**精确极限律**（Bernoulli 卷积）；**撤回"对数正态"**；
   $\kappa_2^{(k)}=2\cdot4^{-k}(1+O(4^{-k}))$；**$k$ 二分**（$k\ge3$ 有界 vs $k=2$ 无界 $\sim3.5621\log\log X$）。
3. 彗星：分支（$p=3$ 因子）、天花板（子积 argmax $=9\,699\,690$，$\Pi_2D=2.8920$ vs 实测 3.3134）、
   **超出量分解 $2.6=2$(微积分)$+0.35$(算术)**。
4. 障碍定量化：上界筛 $r(n)\le C\mathfrak{S}(n)n/\log^2n$；$L^2$ 上界 $\sum R^2\ll X^3/\log^4X$ ⇒ 正比例偶数有表示；
   实测"Poisson 量级"更正（比值 0.62–1.65）。

### 下一步真正值得做的（按价值排序）
1. **算术次级项 $0.35/\ln n$ 的来源**：目前只有实测常数。能不能从奇异级数的二阶展开（$\mathfrak{S}$ 的
   加权均值的下一项）里推出来？如果能，就把"模型误差"压到 $O(\ln^{-2}n)$ 并给出系数——这是纯理论活。
2. **$A(X)$ 的次级项**：窗口是 $[1/8,1]$，模型常数 $1/4$，实测 $0.36	o0.31$ 慢漂。这个漂移值得解释
   （猜测与 $\mathfrak{S}$ 的加权平均的次级项同源）。
3. `docs/CLAIMS.md` 里剩下的 open threads（三元素的 $\ln^{-2}n$ 系数、误差项分布）。
4. **不要**再去顶内核验证上界（用户明确反对）。

### 常见坑（踩过的）
- 消息层会吃掉 LaTeX 表格行尾的 `\`，导致 `Misplaced 
oalign`；写表格后 `cat -A` 复核。
- 本机 `zipfile` 才能解 Lean 的 zip；`7z` 打不开。
- `lake`/`lean` 的核心库没有 `le_refl`/`by_contra`/`linarith`/`Nat.find`/`Nat.sqrt` 的引理。
