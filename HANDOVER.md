更新时间：2027-01-01 17:25（Asia/Shanghai）
作者：Capy / v1 会话

## 最新状态（2027-01-01）

- **目标**：CBG。`paper/STATUS_2027-01-01.md` 一页状态；`paper/ROUTES.md` 末尾（15:35）为最新路线。
- **无条件**：只有 $|F(N)|\ll N$ 系界（$|F(N)|\le0.7479N+o(N)$，HL 的 $\mathcal A(N)$）。
- **条件链（已证）**：$(B)\Rightarrow F(N)=o(N)$（`CONDITIONAL.md` §7）；$(U)$ 逐二进 $\Rightarrow(B)$（§12.1）；
 $(C)\Rightarrow(B)$（§11）。
- **重要更正（`paper/CORRIGENDA_2027-01-01.md`）**：Huang–Li 的「CBG $\iff F(N)=o(N)$」是**条件等价**，
 要 $EH(N^{	heta}(\log N)^{2A+8})$ 与 $EH_\mu(N^{1-	heta})$。所以终点是
 $$(B)\ 	ext{或}\ (U)\ \Rightarrow F(N)=o(N);\qquad F(N)=o(N)+EH_\mu(	heta'>1/2)\Rightarrow	ext{CBG}.$$
- **数值**（`OBSERVATIONS.md` O4/O14/O15 与 `scripts/data/`）：$T(N)pprox0.316N\ln N$；二进块 $pprox$ 对角 $pprox0.28N$（O14：非对角趋 0）；
 $h1$：$\max|S_q|/\sqrt{N/q}\le3.89$（至 $N=10^8$）；$EH_\mu$ 缺口量 $E(Q)\sim\sqrt{QN}$（O15）。
- **死点**（`ATTACKS.md` A39/A41/A45/A47–A51/A53–A56）：(B) 的 $DK>N^{1/2}$ 无工具；GT 3/5 权不合（A54）；
 (U) 等价于非对角和三变量 μ·μ 和（A56）；$EH_\mu$ 的单类二阶矩无大筛（A55）。
- **另一条已交出的线**：`../grh2cbg-verification/`（GRH ⟹ CBG 链的核验；已证否：断在 HL 的 $EH_\mu$）。
- **晚间新增**（10:02–11:02 UTC）：文献扫描 O17–O21（2026-12 的「固定类/任意类 level >1/2」生态）；
  A59/A60（把 Pouly 的"任意类"技术接到 $S_q$ 上的形状不符；顶端块 $q>N/2$ 退化成 $\mu(d)\Lambda(k)\mu(N-dk)$）；
  NOTES 6.28（$\mu(n)\log n$ 的类恒等式）；IDEAS_DIVERGENT / REPORT / ROUND25。

---

以下是 2026-12-19 的旧状态（保留备查）：

## 一句话状态

**阶段论文已写：`paper/STAGE1.md`（约 700 行，2026-12-20，最新一轮为 A19）。** 它是当前唯一"完整可读"的产物：含摘要、§1–§10、试错全程（A1–A19，含撤回记录）、附录脚本清单。新接手者请先读它，再读 `paper/NOTES.md`（工作手稿，§6.4/§6.5 为最新）。

**当前最强结果**：定理 6.4（RH 条件下，每个 $H\ge C(\ln x)^3$ 的短区间含 Goldbach 数；机制 PROVED，输入为 Languasco–Zaccagnini 2012 的 $O(x(\ln x)^3)$ 余项，CITED）。
**当前已关闭的路线**：命题 6.5/6.6 —— "窗口内零点相消"被证明**不存在**；阈值只由冻结余项决定，而 BSP 的无条件 $\Omega(x\log\log x)$ 说明这条机制到不了 $O(1)$。

**本轮另两条结果**：① 命题 6.7（PROVED + BSP 的 $\Omega$ CITED）：只用求和误差的论证**证明不了 CBG**，
地板 $H\gg\log\log x$；② A21（PROVED + CITED）：RH + Montgomery 型配对相关 ⟹ $E(N)\ll N(\ln N)^2$ ⟹
每个 $H\ge C(\ln x)^2$ 的区间含 Goldbach 数——**配对相关只值一个 $\log$**。
另：GS Theorem 1 给出冻结余项的精确形式 $E(N)=\int_0^1(\Psi-I)^2I_N\,d\alpha$（加权 $L^2$），
所以"压误差"本质上是均方（parity 障碍那一侧）的问题。

**Lean 已被用户冻结（除非单独许可，禁止调用 `lake`/`lean`）**，本工作区的主战场是
`paper/NOTES.md`（Markdown 手稿）+ `paper/ATTACKS.md`（攻击日志）+ `docs/CLAIMS.md`（命题台账）。
哥德巴赫猜想（CBG）仍是 **OPEN**，本工作不声称任何证明；所有结论都有 PROVED / NUMERICAL 标签。

## 现在在做什么（如果你接手）

0. **最近一轮（A19，2026-12-20）——一次重大更正**：定理 6.4 的阈值从 $x^{1/3}(\ln x)^3$ 改为 **$C(\ln x)^3$**。
   原因是去查了"这个量的最新误差界"：Fujii 1991 的 $O(x^{4/3}(\ln x)^{4/3})$ 不是最优，
   **Languasco–Zaccagnini 2012 在 RH 下给 $O(x(\ln x)^3)$**（Bhowmik–Schlage-Puchta 2010 给 $O(x(\ln x)^5)$，
   并有无条件的 $\Omega(x\log\log x)$ 下界）。代入窗口相减即得 $H\ge C(\ln x)^3$。
   同时**撤回**此前写过的"$H=(\ln x)^C$ 需要比 RH 更强"（那是拿 $x^{4/3}$ 当最优），
   并确认邻居 v2 引用的"RH ⇒ $[X,X+(\ln X)^{3+\varepsilon}]$"**成立**（出处是 Fujii → BSP 2010 → LZ 2012）。
   落地：`paper/NOTES.md` §6.4（改写）+ §6.5，`paper/ATTACKS.md` A19（+A16 的结清批注），
   `paper/STAGE1.md` §3.3/§6.4/§8 教训 9/开放问题 3、`docs/CLAIMS.md`（Thm 6.4′、Thm 3.2 的更强误差）。

0′. **前一轮（A18，同一天）**：想靠"窗口内零点相消"压阈值，得到两条**负命题**：
   - 命题 6.5（PROVED + NUMERICAL）：$|\gamma|H/x\le1/10$ 时 $\sum_{x<n\le x+H}n^\rho=Hx^{1/2}e^{i\gamma\ln x}(1+O(\gamma H/x))$，
     即低零点在窗口内**满额**贡献，相消原理上不存在（数值 $|S|/(Hx^{1/2})=1.000001\sim1.000250$，`scripts/window_zeros.py`）；
   - 命题 6.6（PROVED）：误差分"可削"（零点项，窗口内缩到 $Hx^{1/2}(\ln x)^2$）与"冻结"（余项只有界，
     相减零收益）。阈值只由冻结余项决定：误差 $x^{1+\theta}(\ln x)^A$ ⇒ 阈值 $x^{\theta}(\ln x)^A$。
   - 结论：阈值与零点相消无关；唯一杠杆是**把冻结余项换小**（这正是 A19 做的事：$x^{4/3}\to x(\ln x)^3$）。
     BSP 的无条件 $\Omega(x\log\log x)$ ⇒ 这条机制天花板在 $\log\log x$ 与 $\log^3x$ 之间，到不了 $O(1)$。
   落地：`paper/NOTES.md` §6.5，`paper/ATTACKS.md` A18，`paper/STAGE1.md` §6.4 末 + §8 A17/A18 + 教训 8 + 开放问题 3，
   `docs/CLAIMS.md`（Prop 6.5 / Prop 6.6 / Cor 6.7）。

1. **前一轮（A10）**：把 "HL 主项超额" 分解清楚。结论是**整条超额都是拱项（奇异积分）级数**：
   `2/ln n + 4.7101/ln^2 n + 13.8361/ln^3 n + ...`，旧的 "0.35/ln n 是算术项" 说法**已撤回**。
   - 精确展开：`S_j = int_0^1 (ln u + ln(1-u))^j du`，`S_0..S_4 = 1, -2, 8-pi^2/3, -48+2pi^2+12zeta(3), 384-16pi^2-96zeta(3)-3pi^4/5`；
   - 复现：`scripts/arch_model.py`（读 `scripts/data/*.csv`，由 `goldbach_verify.exe` 的 `sums`/`sumr`/`rn` 模式生成）；
   - 数据规模：聚合到 `X = 10^9`（精确计数 + 精确奇异级数求和），逐点 `r(10^k)`，`k <= 9`；
   - 结果：取到 `J=2` 时偏差 `<= 0.2%`（`10^8, 10^9`），`J=3` 时 `<= 0.13%`，符号在 1 两侧摆动 ⇒
     `1/ln n` 阶上**没有**可测的算术次级项（`|c| <= 0.03`）。

2. **下一步的候选（按希望排序）**：
   - (a) **注意：A9 的 sup 型充分条件已被 A12 否证**（次弧上 $|S(a/q)|\asymp n/q$，故 $\sup\ge n^{1/2}$，
     假设永不成立）。正确形状是等分布：$\sum_{q\le n^{1/2}}\max_a|\psi(n;q,a)-n/\varphi(q)|\ll n(\ln n)^{-A}$；
     缺口是**范围缺口**（已知只到 $(\ln n)^A$）。下一步：研究能否用大筛/双线性在 $q\in((\ln n)^A,n^{1/2}]$
     的近有理点区间上拿到哪怕部分等分布，并记录死点；
   - (b) 主弧约束分析（"一个加数 = 3" 的切片在圆法里对应什么），确认它与 `r(n-3)` 的循环依赖；
   - (c) k 加数族的三元常数归一化（实测 `R_3/(A_3 n^2/(2 ln^3 n)) ~ 3.09-3.11`，p=2 因子只解释 2）——未解决，别引用任何三元主项常数。

3. **如果哪天用户解冻 Lean**：`D:\Lean\lean4` 里的工具链能过内核的只有
   Util/Basic/Sieve/Check/Bertrand/Decomp/Verify（`checkRange 2000` + `bertrandRange 200`，420 s）；
   `VerifyBig`（`checkRangeFast 100000`）从未跑完。恢复条件见 `docs/LEAN_FROZEN.md`。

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
- 工具链：v2 的 `aria2` 正在下 `D:\lean\v2-dl\lean4371.zip`（16:22 时 991 MB / ~1 GB，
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
2. **$A(X)$ 的次级项**：窗口是 $[1/8,1]$，模型常数 $1/4$，实测 $0.36\to0.31$ 慢漂。这个漂移值得解释
   （猜测与 $\mathfrak{S}$ 的加权平均的次级项同源）。
3. `docs/CLAIMS.md` 里剩下的 open threads（三元素的 $\ln^{-2}n$ 系数、误差项分布）。
4. **不要**再去顶内核验证上界（用户明确反对）。

### 常见坑（踩过的）
- 消息层会吃掉 LaTeX 表格行尾的 `\`，导致 `Misplaced 
oalign`；写表格后 `cat -A` 复核。
- 本机 `zipfile` 才能解 Lean 的 zip；`7z` 打不开。
- `lake`/`lean` 的核心库没有 `le_refl`/`by_contra`/`linarith`/`Nat.find`/`Nat.sqrt` 的引理。

---

## 2026-12-25 — A23：$F$ 的二阶矩 = 全平移 Chowla 和（L² 路线写死）

- 新命题 **6.10**（恒等式，PROVED）：$\sum_{N\le X}F(N)^2=\sum_{n_1,n_2}\Lambda(n_1)\Lambda(n_2)C(n_1-n_2;X-n_1)$，
  $C(h;Y)=\sum_{m\le Y}\mu(m)\mu(m+h)$。⇒ 任何 $L^2$/大筛论证**预设全平移 Chowla**。
- 定量死点：对角 $D=\Lambda^2*\mu^2$ 给 $\sum_{N\le X}D\asymp X^2\ln X$；实测（$N\le4\cdot10^6$）
  $\sum F^2/\sum D=0.827$，非对角 Chowla 部分占 $-17\%$（同阶）。即便拿到正确阶 $\sum F^2\asymp X^2\ln X$，
  Cauchy–Schwarz 只给平均 $\ll X^{1/2}(\ln X)^{1/2}$，与逐点目标 $|F|\le\varepsilon N$ 差 $X^{1/2}$ 倍。
- 新数值（`scripts/parity_fft.py`，numpy FFT；数据 `scripts/data/parity_fft_1e6.txt`、`parity_fft_4e6.txt`）：
  $|F(N)|/\sqrt N\approx1.89\to2.02$，$F(N)^2/N\approx6.5$–$7.7$（$10^3$–$4\cdot10^6$，几乎不变），
  max $|F|/\sqrt N=30.1$ @ $N=4\,084\,080$。⇒ $F(N)=\pm\Theta(\sqrt N)$：真相离目标 $o(N)$ 有 $\sqrt N$ 余量。
- 提醒：`parity_fft.py` 的 `grundy_sieve` 里 $\Lambda$ 用 SPF 生成（已验证 $m=p^k$ 处为 $\ln p$），
  与暴力逐项在 $10^{-10}$ 内一致——可当基准用。
- 接下来：一阶平均（6.9）与二阶（6.10）都已清，剩下唯一入口仍是**逐点 parity breaking**（Huang–Li 的 $EH_\mu$）。

## 2026-12-26 — A24：第一条无条件逐点上界（命题 6.11）

- $|F(N)|\le E(N)=\sum_{n<N}\Lambda(n)\mu^2(N-n)=c(N)N(1+o(1))$，$c(N)=\prod_{p\ge3,p\nmid N}(1-\frac1{p(p-1)})\le1$
  （$c(2^a)=0.74791$，$c(10^k)=0.78728$）。证明：$\mu^2=\sum_{d^2\mid\cdot}\mu(d)$ + Siegel–Walfisz + 尾项；
  Cauchy–Schwarz 无效（给 $0.778N\sqrt{\ln N}>N$）。
- 数值（`scripts/phi_bound.py`，FFT $\Lambda*\mu^2$，$N\le4\cdot10^6$，数据 `scripts/data/phi_bound_4e6.txt`）：
  $E(10^6)/10^6=0.7872$ vs $c=0.7873$；$E(2^{18})/2^{18}=0.7452$ vs $0.74792$；平均 $0.6079=6/\pi^2$ ✓。
- 死点：真值 $2\sqrt N$；从 $0.74792N$ 到 $o(N)$ 需要 $\sum_{p<N}\ln p\,\mu(N-p)=o(N)$（parity 本身）。路线写死。

## 2026-12-26 — A25：$F$ 的 Dirichlet 级数是 Barnes 卷积（命题 6.12）

- 恒等式（PROVED）：$\Phi(s)=\sum_N F(N)N^{-s}=\frac{1}{2\pi i}\int_{(c)}\frac{\Gamma(z)\Gamma(s-z)}{\Gamma(s)}(-\frac{\zeta'}{\zeta}(z))\frac{dz}{\zeta(s-z)}$，$1<c<\Re s-1$，$\Re s>2$。
- 挪过 $z=1$ 主项 $\frac{1}{s-1}\frac{1}{\zeta(s-1)}$ ↔ 系数序列 $N\mu(N)$；数值 $S$ 与 $T=\sum N\mu(N)$ 同阶
  （`scripts/barnes_check.py`，数据 `scripts/data/barnes_check_1e6.txt`）⇒ 只给尺度解释。
- 死点：光滑核（Prop 5.7 精度墙）、零点对 $(\rho,\rho')$ 的二元结构、圆周法现有输入弱于平凡界 $N$。路线写死。

## 2026-12-26 — A26：路线表 + 圆周法形状的"唯一门"（命题 6.13）

- 新建 **`paper/ROUTES.md`**：R1a–R8 逐条标价（需要什么 → 已知 → 差多少 → 状态），并列出已写死清单。
- 命题 6.13（梗概，输入 S-W）：$F(N)=\int_{\mathfrak m}S_\Lambda S_\mu e(-N\alpha)d\alpha+o(N)$，
  主弧 $o(N)$ 用 S-W 算出（$\beta$-积分 $\asymp\min(\frac{2}{qQ},\frac1{|n+m-N|})$，$\sum_{m\equiv N(q)}\mu\ll N e^{-c\sqrt{\ln N}}$）。
- 于是 CBG ⇔ $\mathcal I_{\mathfrak m}(N)=o(N)$。$L^2$ 成本：$\|S_\mu\|_{L^2(\mathfrak m)}=o(\sqrt{N/\ln N})$；
  但 $\|S_\mu\|_2^2=\frac6{\pi^2}N$，且 $L^2$ 整体控制 ⇔ 全平移 Chowla（Prop 6.10）⇒ 无入口。
- 其他输入全弱于平凡界 $N$：CS $N\sqrt{\ln N}$；Vinogradov+$\|S_\mu\|_1$ → $N^{1.3}$；Davenport → $N^2(\ln N)^{-A}$。
- 下一步优先：R1b（Vaughan/Type I–II，"μ 扭曲 BV"）或 R1d（$EH_\mu$）。

## 2026-12-26 — A27/A28：R1b/R1d 动手的结果

- A27：$\mu$ 的 Vaughan 拆分把 R1b 归约到 **TV 型** "$\mu$-扭曲 BV"：
  $\big|\sum_{a\le A}\mu(a)\sum_b\mu(b)\Lambda(N-ab)\big|\le\varepsilon N$（$AB\asymp N$）。它比二点 Chowla 更深（三元相关）⇒ 写死。
- A28：拉到了 Huang–Li 的 $EH_\mu$ 原文（`refs/hl.txt`，arXiv:2005.03811v2）。
  观察：$EH_\mu$ 就是 "$F$ 的类等分布"；随机模型给 $\theta'<1$ 的甜区，联合 $\theta+\theta'>1$ + BV 需 $\theta'>1/2$。
  数值（`scripts/eh_mu_check.py`，$N=2^{16}$，`scripts/data/eh_mu_65536.txt`）：逐 $q$ 偏差 $\approx(0\text{–}2.2)\times\sqrt{V/\varphi}$，无超随机迹象。
- 状态：R1a–R1d 全部有几句话的死点描述，详见 `paper/ROUTES.md` 与 `ATTACKS.md` A26–A28。

## 2026-12-26 — A29：常数缺口 + 两半平衡 + λ-双线性（本日第二轮，≥60 分钟）

- **命题 6.14**：Huang–Li Thm 1.1 的 $\mathcal A(N)$ 与命题 6.11 的 $c(N)$ 逐项相同
  ⇒ CBG ⇔ $\inf\{c:|F(N)|\le cN\}=0$（已证 $\le0.74792$，实测 $\approx2.4/\sqrt N$）。
- `scripts/parity_split.py`（FFT）：$\Sigma_\pm\approx0.39N$ 各半；$N=10^6$：$F=71.22$，$|F|/E=9.05\cdot10^{-5}$。
- 偶数 $N\le4\cdot10^6$ 标准化：$\mathbb E|F|/\sqrt{c(N)N}=2.70$，$\mathbb E F^2/(c(N)N)=11.67$（$\sigma\approx3.42$，高斯自洽）。
  更正：奇数 $N$ 的 $F$ 不是可忽略的（$\mu(N-n)=-\mu((N-n)/2)$，仍是同型对象）：$N\le10^6$ 实测偶数 $\mathbb{E}|F|/\sqrt N=2.34$、奇数 $1.50$。
- **命题 6.15**：$F(N)=\sum_{d\le\sqrt N}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)$（$N=300$ 数值验证）。
- 文献检索（本轮）：$\lambda$ 在移位素数上的单点平均被明写为 intractable；只知双重平均 $=o(z\pi(x))$（= 命题 6.9）。

## 2026-12-26 — 本日第三轮（10:36 起，60 分钟+）小结

- A30：命题 6.16（λ-双线性拆分的收敛版）：$F(N)=\sum_{d\le N^{1/2-\delta}}\mu(d)\sum_{k<N/d^2}\Lambda(N-kd^2)\lambda(k)+O(N^{1/2+2\delta}\ln N)$；
  内层是 λ-AP 一致分布问题（Matomäki–Radziwill 型只到"几乎所有模"）。
- 数值诊断：$T_1=\sum_k\lambda(k)\Lambda(N-k)$ 是纯随机量级（$N=10^6$：$T_1=-3345$，$\sqrt{N\ln N}=3715$），
  而 $F=71.22$ ⇒ **相消发生在 $d$ 的求和里**（$|T_1|/|F|=47$）。
- 检验 Huang–Li 的中心关系 $\tilde r-\mathfrak S N\approx-\mathfrak S F$：在 $N\le10^6$ 不可见
  （比值 0.92/3.28/-0.81），因为 $O(N(\ln N)^{-A})$ 的误差比 $\mathfrak S F$ 大 —— 它是"渐近阶"陈述。
- STAGE1 摘要加了第 (六) 段（常数缺口、$F$ 的完整画像）。
- 注意：`\b`（`\big`）在 heredoc 里会被吃掉一个字符（本次修过一次）；写 LaTeX 用 `edit` 工具或 Python 写文件。

## 2026-12-26 — 第三轮（10:36–11:36，60 分钟）总账

- 路线表 `ROUTES.md` 更新（R1a–R1d + 常数缺口 + λ-双线性 + λ-AP 路）；STAGE1 摘要加 (六) 段、参考文献补 5 条。
- 数据延伸：`parity_fft.py` 至 $N\le1.68\cdot10^7$（$\sum F^2/\sum D=0.8145$）；$2^{25}$ 因 MemoryError 失败（内存上限 ≈ 2^25 复数数组）。
- 小结论：$\sum|F|$ 的 $L^1$ 平均也证不出（A32）；$EH_\mu$ 必须是对数级均匀性（$\ln^{-A}$）而非幂节省；
  $\tilde r-\mathfrak SN$ 与 $-\mathfrak SF$ 仅渐近等价（$N\le10^6$ 相关 0.65）。
- 命题 6.9 的定量形式 $|S(X)|\ll X^2e^{-c\sqrt{\ln X}}$ 已记。
- 未做/待做：$EH_\mu$ 的"加平均"弱化形式；常数 $c(N)$ 的任何严格改进；λ-AP 一致界（Matomäki–Radziwiłł 路线）。

## 2026-12-26 — 第四轮（12:20 起，60 分钟）

- A33：$EH_\mu$ 可弱化（$\max_a$ 去掉，只留 $a\equiv N \bmod k$；$\max_{y<N}$ 不可去——Lemma 4 用它）。
  实测 $N=2^{16}$：$\sum_{k\le K}|D_k|$ 按 $\sqrt K$ 增长（K=256：6713 vs 随机 $\sqrt{VK}=12989$）；$N=2^{18}$：25418 vs 27731（比值 0.92）。
- 数值：$F/\sqrt{c(N)N}$ 几乎严格高斯（分位、峰度 0.31、$E|z|$ 全中）；$V_1=\sum\Lambda^2\mu^2$ 模型方差 8.30N @1e5 vs 实测 6.51N（小 22%）；
  命题 6.10 的逐 $h$ 闭环（$X=2^{14}$：$\sum_{h<X/2}W(h)=0.742\sum F^2$，$h=0$ 占 90%，非对角分散）；
  "对位移取对数平均"是初等的（$\sum F/N$：−9.3…−36.4），与 Tao 的"对底数取对数平均"是不同对象。
- 文档：STAGE1 §6.4 更正 Linnik/Kátai 归属；README 加"理论主稿"索引；`.gitignore` 加 `__pycache__/`。
- 下一步优先（第五轮）：$EH_\mu^{\rm weak}$ 的分布何时能无条件得到（哪怕弱形式）；常数 $c(N)$ 的任何严格改进；λ-AP 一致界。

## 2026-12-26 13:13 — 第五轮收尾（12:20–13:20）

- 复跑验证阶梯：`goldbach_verify.exe verify 10000000000`（7m18s：sieve 65.8s，verify 262.3s；
  verified_even=4 999 999 999，max minimal prime 1877 @ 7473202036；Bertrand 到 5e9，最大间隙 354 @ 4302407359）—— 与 `docs/FRONTIER.md` 一致。
- A33：$EH_\mu$ 弱化（去 $\max_a$）+ 弱版左边实测（$N=2^{16}$：6713；$N=2^{18}$：25418 vs 随机 27731）。
- A34 / 命题 6.17：$\sum_{h\ge1}C(h;Y)=\frac12(M(Y)^2-\sum_{m\le Y}\mu^2(m))=-0.304Y$（精确），解释非对角负漂移。
- A35 / 命题 6.18：$\sum_{N\le X}F^{2k}$ = $2k$ 点 μ 相关之和 ⇒ 实测高斯性 = Chowla 全阶的数值体现。
- 文档：`paper/SUMMARY.md`（一页总览）、STAGE1 §6.11、README 索引、ROUTES 加 Cantarini 2026 条目。
- **外部数据**（用户提示）：Oliveira e Silva 的 Goldbach 验证页 https://sweet.ua.pt/tos/goldbach.html
  （到 $4\cdot10^{18}$，含最小 Goldbach 分拆用到的素数统计表）可下载对照；OEIS A002375 = 哥德巴赫分拆数。
- 下一步：读 Cantarini arXiv:2607.09110 的"平均"结构，看能否弱化 $EH_\mu$ 的 $\theta'>1/2$ 需求。

## 2026-12-26 — 第六轮（13:18 起）：纯推导为主

- **命题 6.11′（BV 版，误差显式）**：$E(N)=c(N)N+O(N^{3/4}(\ln N)^{1+B/2})$，用 Bombieri–Vinogradov（模到 $N^{1/2}$）替代 S-W；
  对一切 N 成立（不要求偶数）；常数 $c(N)=\prod_{p\nmid N}(1-\frac1{p(p-1)})$。
- **`paper/CORE.md`**：把 8 条能写全证明的命题（6.9、6.10、6.11′、6.17、6.18、6.15–16、6.19、EH_μ 的"超随机 $N^{-1/4}$"）写成自足形式 + 依赖图。
- **命题 6.19（GRH 路线）**：$|F(N)|\ll N(\ln N)^2$（用 $\Lambda=\mu*\ln$ 展开 + GRH 类求和 $y^{1/2}\ln^2$）——
  反而不如无条件 $0.74792N$。⇒ 这条路 GRH 不解决问题。
- **A36**：只用 (P)+筛+BV 推 $F=o(N)$ 的逐步尝试：断在 (Dμ)（$\mu$ 在 AP 的分布，$Q=N^{1/3}$）。

## 2026-12-27 — 第七轮（12:36 起，纯推导）

- 四条工作节奏规则写入 `AGENTS.md` §5（先看时间 / 末段列路线并动手 / 不用 sleep / 每轮更新 AGENTS.md）。
- 命题 6.11′（BV 版、误差 $N^{3/4+o(1)}$）；6.19（GRH 路线只到 $N\ln^2$）；光滑权正交；短窗口版（Huxley）。
- `STATE.md`（蕴含图 + 三条定量距离）、`HL_AUDIT.md`（HL 定理骨架核对）、`CORE.md` 扩到 8 条。
- Cantarini 2026（arXiv:2607.09110v2）线索 + "反光滑不行"的说明；$\sum_{h\le H}C(h)$ 部分和非线性（数值）。

### 第七轮补充（12:53–12:58）：**文献突破** — LWW 2026 + Quasi-RH ⟹ CBG

- 读到 arXiv:2610.20242v2（Lü–Wang–Wu）：无条件 $\sum_{p\le x}\mu(p+2)=o(\pi(x))$（Thm 1，HL–Chowla 的二点实例）。
  **Remark 3：在 Dirichlet $L$ 的 Quasi-RH 下，位移可推广到一切 $h_1\asymp x$**（细节留读者）。
- 取 $x=N$、$h_1=-N$ ⇒ $F(N)=o(N)$ ⇒ **CBG 在 Quasi-RH 下成立**（条件定理；Remark 3 无证明 ⇒ CITED）。
- 新文件 `paper/LWW_AUDIT.md`（骨架核对）；`paper/NOTES.md` §6.17；`paper/STATE.md` §6 与 A′ 路线；`docs/CLAIMS.md` §10。
- 下载：`refs/lww.html`（部分 1.8MB/2.9MB）、`refs/lww.txt`。
- 下一步（给接手者）：细读 LWW Prop 2.2（小模数 $q\le(\log x)^B$ 限制）与 Prop 4.x，看 Quasi-RH 如何替换；
  或者反过来把 $h\asymp x$ 的 Type II 三重相关难点击穿（A38）。

## 2026-12-31 — 第十三轮（"条件证明级"）：`paper/CONDITIONAL.md`

- **已证（新）**：引理 2 (Q$_\Theta$)：quasi-RH(Θ) ⇒ 对一切 $q\le X$、$|t|\le X^C$：$\big|\sum_{n\le H}\mu(n)\chi(n)n^{it}\big|\ll H^{\Theta+\eta}\log^2$（Perron 移位 + 零点自由区）。
- **已证**：Abel 引理 $|I_d(N)|\le 2\ln(N/d)\max_y|S_d(y)|$ ⇒ $|F(N)|\ll\sum_{d<N/2}\ln\frac Nd\max_y|S_d(y)|$ ⇒ 无条件 $N(\ln N)^2$。
- **条件定理装配表**（LWW 每一步换什么）——唯一缺口 = §4 Type II 在 $h=-N$ 的复算。
- **否证**：绝对型 (D$_\mu$)：$\sum_{d<N/2}\ln\frac Nd\max_y|S_d(y)|=o(N)$ —— 数值 $T_w(X)/X\approx2.1$ 不降 ⇒ 作废（`deh_check2.py`）。
- 数值/脚本：`deh_check.py`、`deh_check2.py`、`vaughan_split.py`（Vaughan 分段：$h=2$ 与 $h=-N$ 的 S1/S2 同阶）、`qtheta_check.py`|($\max_{h\le 10^6}|M(h;\chi)|/\sqrt h\le 0.52$）。
- 下一步：§4 的复算（最难）；或者从 Lichtman 的 graph-expansion 方法另开一路。

### 同轮追加（19:42–20:13）：(B) 的单假设形式 + 手工推导尝试 A39

- `CONDITIONAL.md` §7（定理 2）：把条件定理写成单一双线性假设 (B)（Vaughan 展开，完全自足），并说明只需对 $a_d=\mu(d),b_k=\Lambda(k)$。
- §8 数值：$T_3$ 的二进块 $\max|S|/N$：$5.6\cdot10^{-3}(10^5)\to2.3\cdot10^{-3}(3\cdot10^6)$，缓慢下降（~$N^{-0.26}$）。
- `ATTACKS.md` A39：用 Cauchy–Schwarz + (Q$_\Theta$) 试证 (B)；对角段 $\ll N\ln^2$（可以），死点在**非对角的两线性型 $\mu$-$\mu$ 相关**（固定仿射型的两点 Chowla 2026 结果不覆盖）。

## 2026-12-31 21:04–22:03 — 第十四轮：`DISTANCE.md` + (B) 的小模数区已证 + A40/A41

- `paper/DISTANCE.md`（+ `STATUS_2026-12-31.md`）：逐条路线的"已知最强/目标/差多少"量化总表；
  cabling: $c\le0.7479116$；实测 $|F|/\sqrt{c(N)N}\approx2.4$；EHμ 差 $N^{1/4}$；短区间差 $(\ln x)^2$。
- `CONDITIONAL.md` §9（PROVED）：$\tau$-加权 BV ⇒ (B) 在 $DK\le N^{1/2}L^{-B}$ 成立；开区域 = level $>1/2$（与 EHμ 的 $\theta'>1/2$ 同一段）。
- `ATTACKS` A40（对 $k$ 的 CS：更差，对角只给 $\sqrt{NK}$）、A41（BDH 二阶矩：$Q\sqrt N\ln^3$，同一 $1/2$ 边界）。
- 数值：$T_3$ 二进块 $\max|S|/N$ 到 $N=4\cdot10^7$：$4.7\cdot10^{-4}$（从 $10^5$ 的 $5.6\cdot10^{-3}$；拟合 $N^{-0.41}$）。
- (Dμ) 精化版数值 `dmu_ref_check.py`：$T_w^{rm ref}/X=1.65$–$1.82$；按用户指示留在**路线图最末分支**（不写"作废"）。

## 2026-12-31 22:37– — 第十五轮（纸笔轮，用户要求"少算、多在纸上做"）

用户批评"数值验证太多"，要求以纸笔推导为主、不许 sleep。本轮全部为纸上推导：

- **NOTES 6.21：撤回**。曾写 $(\mu*\Lambda)(n)=\mu(n)\ln n$ 并"推出" $F(N)=\ln(N/2)C(N)+O(\cdot)$、
  CBG ⟺ $C(N)=o(N/\ln N)$；**两者都错**（正确符号是 $(\mu*\Lambda)(n)=-\mu(n)\ln n$；且
  $\sum_{dk<K}\mu(d)\Lambda(k)\mu(N-dk)
e F(N)$）。$N=200$ 的数值反例：$F=-7.4115$ vs $-37.46$。已全部撤回。
- **CONDITIONAL §9 加权 BV**：从 CITED-STANDARD 变成 **PROVED**（经典 BV for $\mu$ + $\tau(q)\le q^{o(1)}$ 吸收，一行）。
- **CONDITIONAL §2.1 引理 2**：Perron 分母写错（$\frac{H^s}{s-it}$ 应为 $\frac{H^s}{s}$），已修正并补留数项讨论。
- **CONDITIONAL §3**：修掉一段被 `\f`/`\n` 吃掉的乱码，并把常数 $0.85N$ 修成 $0.423N=\frac N4(\ln2+1)$。
- **CONDITIONAL §11 定理 3**：(C)（一致两点 Chowla）⟹ (B) ⟹ CBG：CS over $d$ 的对照计算与
  小 $K$/大 $D$ 块的换元 $n=eu$；原写"(C) 在 $X=N$、斜率 1 处自指⟺CBG"——**该句已随 6.21 撤回**。
- **ATTACKS A42**：用 (Q$_\Theta$) 经特征正交换 AP 和 ⇒ 点态 $|S_q|\le N^\Theta$，被 BV 彻底压住（死点定量）。
- **ATTACKS A43**：(C) 归约的收尾与自指；下一步可问"短程片段（$c_iX\le N$, $X\le N^{1-\delta}$）是否真弱"。
- 读 LWW §4.2：Type II 用的是 HRP 型算子/行列式机器（$\mathbf 1_{bmn-ars=-2(b-a)}$ 的算子构造），
  换 $h=-N$ 要重做整节，不是纯局部因子问题 ⇒ 缺口仍在，下一轮要么复算 §4，要么从 graph-expansion 另开一路。

- **CONDITIONAL §7 两处更正（2026-12-31）**：(a) Vaughan 恒等式第三项**应是 $k>V$**（旧稿写 $k\le V$；$U=5,V=7,N=300$ 的数值检查显示旧版对一切 $n>V$ 都不成立，新版除 $n\le V$ 首 5 个值外全部吻合），$T_3$ 相应改为 $\sum_{k>V}$；(b) (B) 的适用范围放宽为所有 $D,K\ge1$（旧稿 $D,K\ge N^{\delta}$ 与 $T_2$ 的小块不匹配）。定理 2 的结论与证明结构不变。

## 2027-01-01 — 第十六轮（纸笔轮，01:42–02:42 北京）：手稿 + §4 复算清单

- 新增 **`paper/MANUSCRIPT.md`**：把十月以来的结果合成一份自足手稿（含上一轮的全部更正后的正确陈述）：
  §1 两条恒等式（Abel 形式 / AP 形式）+ $I_1=o(N)$；§2 无条件界（0.7479116、$N(\ln N)^2$）；
  §3 (Q$_\Theta$) 引理、Theorem 3.2 ((B)⟹CBG)、Theorem 3.3 ((C)⟹CBG)、与 LWW 的关系；
  §4 数值画像；§5 精确死点 A39–A44；§6 文献。
- 新增 **`paper/LWW_S4_PLAN.md`**：LWW §4 在 $h=-N$ 的复算工作清单（4.1–4.8 每步对 $h$ 的依赖；4.4 的 $T$ 是
  $\det=-1/2$ 的整矩阵，$h=-N$ 需 $\det=-1/N$ ⇒ 非整（`LWW_AUDIT` §11 记了 $T$ 的确切形式）。
- `ROUTES.md` 更新了"更正后的路线状态表"。

- 复算（本轮）：`bilinear_check.py` at $N=5\cdot10^6$: $\max|S|/N=1.12\cdot10^{-3}$（记 $1.1\cdot10^{-3}$ 一致）；$N=10^7$: $7.81\cdot10^{-4}$（记 $7.8\cdot10^{-4}$ 一致）。

- （续）$N=2\cdot10^7$: $7.48\cdot10^{-4}$；$N=4\cdot10^7$: $4.68\cdot10^{-4}$ —— 与 §8 的文档值全部一致。

## 2027-01-01 08:28 北京（第十七轮，用户提醒"数据要持久化"）

- **落盘**：`scripts/data/bilinear_rerun_2026-12-31_2027-01-01.txt`（$N=10^6\ldots4\cdot10^7$ 六个重跑值 + 时间戳 + 命令），
  以及 `scripts/data/README.md`（**数据索引**：每个数据文件 → 产生脚本 → 支撑的文档/命题）。
- `docs/CLAIMS.md` §12：登记手稿、§4 的 $T$、数据持久化、A45。
- `ATTACKS.md` A45：符号型 / Pierce 展开线（Mangerel、Shusterman、Li–Liu 1+1.9）只给非极值性，给不出 $o(N)$。
- 教训（写给后来者）：**每个跑过的验证都要落盘**（值 + 命令 + 时间），否则上下文一压就没了。

## 2027-01-01 08:45–09:05 北京（第十八方，按用户七条纪律）

- `AGENTS.md` §7 改成**用户七条纪律**（开工/收工看时间、末段列路线并试、不用 sleep、每轮读更新 AGENTS、
  数据持久化以便复用、明确数值用途+慎用大规模、跑验证时不停工）。
- `paper/OBSERVATIONS.md`：**观察记录**（数值=观察，要留要反复看）。新增 O1b：块和随机模型
  $\mathrm{sd}\approx\sqrt{N\ln K}$ 与观测 $\max|S|\approx\sqrt N$ 吻合 ⇒ (B) 余量 $N^{-1/2+o(1)}$。
- `ROUTES.md`：2027-01-01 路线表 R1–R10 + 本轮试了什么。
- 重跑：`bilinear_check.py 3000000` → 0.00232（与记录一致，第二次重跑）；`qtheta_check.py` 复核 ≤0.53。

## 2027-01-01 09:00 北京（第十九方：观察记录 + (H1)）

- `paper/OBSERVATIONS.md` 扩到 O1d（逐 $q$ 检验 (H1)：$\max|S_q|/\sqrt{N/q}\in[2.4,3.5]$，均值 0.481，$N$ 到 $4\cdot10^6$）、
  O2（$F/\sqrt N$ 分布：rms 3.03、平均 2.24、中位 1.76 ⇒ 2.4 是"平均量级"）、合成段。
- **假设 (H1)**：$|S_q(N)|\ll_\epsilon N^\epsilon\sqrt{N/q}$。观察支持；给出 (B) 在 $DK\le N^{1-\delta}$。
- 新脚本：`scripts/h1_check.py`；数据：`scripts/data/h1_check_2027-01-01.txt`。
- （续）O2 的数：$X=10^5$：rms 3.03、mean 2.24、median 1.76；$X=10^6$：$\sum F^2/\sum D=0.92$；
  随机模型 $\mathrm{sd}=\sqrt{\frac6{\pi^2}N\ln N}$ 的比值 $1.14\to1.04\to1.03\to1.018$。

## 2027-01-01 09:03–09:23 北京（第二十方：九条纪律 + (H2) + $T(N)$ 观察）

- `AGENTS.md` §7 改为**用户九条纪律**（新增：末段列后续计划并执行、路线图要留"暂不使用"一级并记录否证）。
- `MANUSCRIPT.md` §3.5：加 **假设 (H2)**（平均版）：$\sum_{q\le Q}|S_q|^2\ll N(\ln Q)(\ln N)^{O(1)}$；**推论**：(H2) ⟹ (B) 在 $DK\le N^{1-\delta}$（CS）。
- `ROUTES.md`：R11 (H1) / R12 (H2)；覆盖范围；**顶端块 $DK\asymp N$ 上 $S_q=\mu(N-q)$ ⇒ 顶端块同义反复就是原题**（不能靠 (H1)/(H2) 或 CS）。
- `ATTACKS.md`：**A47**（(H2) 展开 = 对角 $\frac6{\pi^2}N\ln Q$ + 非对角 = 变斜率两点 Chowla，同 A39 的墙）；**A48**（想用 MRT 两点相关：AP 模 $q$ 到 $N^{1/2}$ 的缺口 $N^{1/2-o(1)}$）。
- **观察 O4 续**：$T(N)=\sum_{q\le N}|S_q|^2$：$T/N=3.95(10^5),4.01(2\cdot10^5),4.16(5\cdot10^5),4.47(10^6)$；$T/(N\ln N)=0.34,0.33,0.32,0.324$；
  部分和 $T(Q)/(N\ln Q)=0.138,0.201,0.236,0.252$（$Q=100,300,1000,2000$，$N=10^6$）⇒ 形状 $\sim\sum_{q\le Q}N/q$。
  与 BDH 上界 $NQ\ln N$ 在 $Q=N$ 处差 $N/\ln N$ 倍。
- （续）h1_check 扩到 $N=5,6,8\cdot10^6$、$10^7$、$1.2\cdot10^7$（max 3.21/3.35/3.76/3.35，mean 0.47–0.48，**不涨**）；数据入 `scripts/data/h1_check_2027-01-01.txt`。
- **二进块**：$\sum_{Q<q\le2Q}|S_q|^2/N\approx0.28$（$N=10^6$）对 $Q\ge128$ 是平的；$N=3\cdot10^6$ 复测 0.25–0.27 ⇒ 逐二进 (H2) 直接数值支持。
- **最干净的条件链（09:12）**：**逐二进 (H2)（$\sum_{Q<q\le2Q}|S_q|^2\ll N$ ∀二进 $Q\le N$）⟹ (B) ⟹ CBG**；(H1) 多余。
- 手稿 §3.5 曾有 `\big`、`\frac`、`\times` 的转义被吃（control chars）；已修复并扫描全 md 无残留。

## 2027-01-01 09:42–10:50 北京（第二十一/二十二方：强度审计 → 路线选 (B) → 文献定位）

- `DISTANCE.md` §6 强度审计：(H2) 比 GRH 强（$Q=N^{1/2}$ 处差 $N^{1/2}$）；CBG 不含单 $S_q$ 控制 ⇒ (H2) 远强于 CBG。条件链强弱排序：(B)（最弱）→ (C) → (Q$_\Theta$)+LWW §4 → (H1)/(H2)。
- `OBSERVATIONS.md` O6：**Hooley 1975 的 BDH for μ**（全类求和）是定理：$\sum_{q\le Q}\sum_{a}|M|^2=\frac6{\pi^2}NQ+O(N^2L^{-A})$；
  数值核对 $N=10^5,Q=1000$：$5.743\cdot10^7$ vs $6.079\cdot10^7$（0.945）；单类 $T(Q)=2.03N$。⇒ (H2) = **单类 BDH**，无已知定理。
- O5：固定 $(k,l)$ 两点和 $\pm\sqrt Q$（6 组）；O7：$\lambda$ 的 $T_\lambda/N=12.59$（0.91 $N\ln N$），dyadic 平 ~0.68N（μ 0.28）。
- `ATTACKS.md` A49（固定型 Chowla 逐项可用但 $\sum_{k,l}$ 发散 $N^2/Q$）、A50（均匀性要求；三族现有结果定量不够）。
- `ROUTES.md` 09:50 路线决定：攻 (B)。`LWW_AUDIT` 补读 4.4：$T$ 需要 $h\mid P_1-P_2$，$h=-N$ 拿不到 ⇒ 换 $T$ 不通。
- `ROUND21_REPORT.md`。回归：`abel_check.py`（0 违规）、`qtheta_check.py` 通过。
- （10:03 续）GT Def 3.5（任意三分拆的三重卷积）已读：我们的 $c_q$ 是固定两重卷积 ⇒ 不合；GT 的 $a$ 又固定（Prop 9.1）。
  O9：残类 $|a|\asymp x$ 均匀性是独立障碍（$\Lambda$ 版最好 153/256，障碍 $2/3$）。⇒ 提高 (B) 已知区域的路暂关。
- 小核：$(\mu*\Lambda)(n)=-\mu(n)\ln n$ 数值 0 违规（$n\le2000$）。$T(8\cdot10^6)$: $T/N=4.91$（0.309）；dyadic 顶块 0.270–0.304 仍平。
- （10:17）随机模型对照：独立符号伪 μ 给 0.60，真 μ 0.316（一半）；对角局部因子常数 0.428（观测 0.46）。
- Hooley BDH 的证明机制搬不到单类（重排 → 两线性型相关）。全类 BDH 对角=主项 ⇒ 它说"非对角可忽略"，单类非对角同阶。
- $T(1.3\cdot10^7)$: 5.01（0.306）；dyadic blocks at $10^7$: from $Q\ge512$: 0.252–0.312。
- 新文件：`paper/INDEX.md`、`paper/STATUS_2027-01-01.md`、`paper/ROUND23_REPORT.md`；`CONDITIONAL.md` §12 统一陈述；`DISTANCE.md` §6–8。
- （10:35）$T(N)$ 系列收到 $2\cdot10^7$：23 点，$T/(N\ln N)$ 均值 0.317，sd 0.015，范围 0.279–0.340。
- 模型对照：真实 $\mu^2$+随机符号 → 0.415（=局部因子 0.428）；真 μ → 0.316（差 0.76 是符号相关）。
- 全范围对角 $D(N)/N=6.04$（$N=10^6$）= $0.428\ln N$ ✓；非对角 $-1.57N$。
- 「(U) ⟹ CBG」补全为 `CONDITIONAL.md` §12.1（含顶端平凡性的注）。
- （11:04 北京）h1_check 扩到 $N=5\cdot10^7$（max 3.58，$q=1024569$；mean 0.481）；范围 $10^4$–$5\cdot10^7$ 的 max 一直 2.4–4.0。
- 收束：`FINAL_ANALYSIS.md`（三条路各缺什么、接手三件事）；一天数据全在 `scripts/data/{TN,h1_check}_2027-01-01.txt`。

## 2027-01-01 13:15 北京：GitHub 上架

- 新仓库：https://github.com/nondev10/goldbach-wonder-capy-a1 （public，main）。
- 头条 README 重写（旧版存 `README_LEGACY.md`）：条件定理 (B)⟹CBG、(C)⟹(B)、(U)⟹(B)⟹CBG；
  明确标出 quasi-RH 路线的缺口（LWW §4 的 h=-N）；声明 CBG 仍开放、无数值伪装证明。
- remote `origin` 已设，`git push -u origin main` 完成。

## 2027-01-02 00:16 北京（16:16 UTC）A68–A72 一轮：$T_3$ 的净形状

- **净结论（$U=V=N^{1/4}$，A71）**：$T_1,T_2$ 均无条件（BV，$q=dk\le N^{1/2}$），$T_3$ **整段**是缺口；
  $T_3=\sum_{d>N^{1/4},k>N^{1/4},dk<N}\mu(d)\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm)$。
  （A68 曾称 $h\le N^{1/2}L^{-B}$ 段无条件——是空段，因 $c_h$ 起于 $h>N^{1/2}$；A69 曾称 $m\le N^{1/3}$ 无条件——加权 BV 不成立，$w=\mu$ 反例。两条都已撤回。）
- **A69**：按 $m$-层拆，唯一"平衡带" $m\in(N^{1/3},N^{1/2}]$；三变量 $m\sim N^{1/3},d\sim N^{1/4},k\sim N^{5/12}$ 同阶 ⇒ 三元 Type III。
- **A70**：$n$ 向 CS 对角 $=\frac{N\ln N}{6\pi^2}$ 只给 $N^{5/6}$；非对角 = 不平衡线性型 μ-相关（形式 $\asymp N$、长度 $\asymp N^{2/3}$，MRT 覆盖不了）。
- **A72**：$T_3(m)=S_{\rm all}(m)-E_1-E_2+E_{12}$，$S_{\rm all}=-\sum_{n\le N/m}\mu(n)\ln n\,\mu(N-mn)$（log-加权二元 Chowla，不平衡），$E_1$ 的模 $q=md$ 可达 $N^{3/4}$（BV 盖不住）。数值核对至 $10^{-13}$（$N=2000,m=3$）。
- **O24**（块级数值）：$DK>N/2$ 的块反而最小（$2\cdot10^6$: 6.8e-4 vs 全局 1.96e-3；$1.6\cdot10^7$: 1.66e-4 vs 6.63e-4）；最烫在 $DK/N\approx0.2$–0.4。见 `scripts/data/bil_2e6_blocks.txt`、`bil_1.6e7_blocks.txt`。
- 新脚本：`scripts/t3_check.py`（$T_1,T_2,T_3$ 分离，$U=V=N^{1/4}$；数据 `scripts/data/t3_check_2027-01-01.txt`）。
- 待办：T-A69a（加权 BV / BDH-with-weights 的正式化）。

## 2027-01-02 12:45 北京（04:45 UTC）新一轮：弱化假设 (B′) / (B′′) 与数值跟踪

- **主靶已换成 (B′)**：$U=V=N^{1/4}$，$S_m=\sum_{n\le N/m}c_n\mu(N-mn)$（$c=\mu_{>U}*\Lambda_{>V}$）。
  (B′)：$|S_m|\ll\sqrt{N/m}(\ln N)^C$ ⇒ $|T_3|\le2N^{3/4}L^C$ ⇒ $F(N)=O(N^{3/4+o(1)})=o(N)$ ⇒ 加 $EH_\mu(\theta'>1/2)$ 即 CBG（`CONDITIONAL.md` §13）。
- **(B′′)**（$L^2$ 版，更弱）：$\sum_{m\le N^{1/2}}|S_m|^2\ll N(\ln N)^C$ ⇒ 同一结论（CONDITIONAL §14）。
- **CONDITIONAL §15**：条件定理——若 $\mu$ 有超 $1/2$ 级单类分布 $\mathrm{Dist}_\mu(\eta)$（$\eta=4/7$ 为 FI 型），$T_3$ 的 $h\le N^\eta$ 段无条件（黑盒条件下）。
- **数值**（`band_check.py`，带 $m\in(N^{1/3},N^{1/2}]$）：$\max|S_m|/\sqrt{N/m}=6.97,5.83,6.85,6.34,7.00$ 于 $N=2\cdot10^6,10^7,2\cdot10^7,4\cdot10^7,8\cdot10^7$（**不涨**）；
  $\sum S_m^2/N=2.71,3.89,6.02$；非对角（扣掉 $\mu^2$ 真对角 $DT$：$1.182,2.703,4.189$ 倍 $N$，于 $3\cdot10^5,2\cdot10^6,10^7$）≈ 0（O31 更正）。
- **新记号 O30/O31**（OBSERVATIONS）：(B′′) 数值；非对角 ≈ 0。
- **等待中**：`bilinear_check 64000000`（块级数据）。

## 2027-01-02 22:31 北京（14:31 UTC）：A84–A85 + NOTES 6.35 + SUMMARY 更新

- A84：核 $K(n_1,n_2)$ 的 divisor-switch 换元（$u=N-mn_2$）：$K=\sum_{u\equiv N(n_2)}\mu(u)\mu((n_1u+N(n_2-n_1))/n_2)$，数值核对 ✓。仍是"两线性型 μ-相关"。 
- A85：该换元循环（$j\mapsto q_0-j$ 回原式）。
- NOTES 6.35：大筛对 (U) 只给 $N^2/Q+NQ$（$Q\sim N^{1/2}$ 时 $N^{3/2}$）。
- SUMMARY.md 追加"2027-01-02 更新"：缺口 = 单个 $T_3$；弱化靶 (B′)/(B′′)；数值；已封死的清单。
- **git remote 已改 SSH**（`git@github.com:nondev10/goldbach-wonder-capy-a1.git`），push 秒回。
- 本轮起停掉长数值跑（用户批评；数据不再给概率加分）。
