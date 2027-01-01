# IDEAS_DIVERGENT_2027-01-01.md —— 发散：跳出教科书三板斧

用户 2027-01-01 17:50 点名："你的方法太平凡了，再认真地发散一下。"
本文件是自由发散清单（未验证的念头，不等于承诺；每条后面标"可试/评估"）。

## A. 单类大筛（Single-class large sieve）
要的是 $\sum_{q\le Q}\max_a|\Delta_q(a)|$；大筛只给 $\sum_a$。能不能造"只对固定类 $a=N$ 的大筛"？
思路：$a=N$ 的选法在几何上对应 $\{(x,y): v\equiv\lambda u \bmod Q\}$ 的格点，行 slope $\lambda$ 可以
像 Lichtman 的 $\Lambda_\lambda$ 那样做成"格点面"；大筛本质上是 L² 的正交，做一个 constraining lattice 版的。
**评估**：这是把 Lin/Lichtman 的 determinant 机制抽出来的主要障碍；不借 GRH 的版本没人做成过。

## B. 反证 + 结构（把"没有表示"变成强约束）
设偶 $N_0$ 可表为零。则全部 $N_0-p$（$p<N_0$）都是合数（已知它们必非素数）。
能不能从"全都合数"里抽出可算的矛盾？（例如对 $\sum_{p} \log(N_0-p)$ 用 Selberg 筛 ＋ 上下界夹逼）
**评估**：这正是 "parity problem" 的核心本相；任何"逐点"的上下筛碰到 parity 都会崩。值得一试但大概率只是换一种方式撞墙。

## C. 函数域类比（$\mathbb F_q[t]$）
在 $\mathbb F_q[t]$（$q$ 固定）里"哥德巴赫"（$A=B+C$ 两个 monic 不可约多项式）已可解（函数域圆法）。
试着把它的机制（L-函数 + 特殊合成）翻译回 $\mathbb Z$。**评估**：翻译回 $\mathbb Z$ 时缺 Eckmann–Hilton 的 $q$ 参数（$q$ fixed），经典障碍。

## D. 熵 / 信息论
"每个 $p$ 都让 $N_0-p$ 合数" ⇒ 一个"没有素数"的集合 $\{N_0-p\}$ 的熵约束。

## E. 自守形式 / 谱分解
用自守 $L$-函数的谱大筛（Blomer–Man 等）去代大筛：题里"单类"是 $a=N$，对应在模 $q$ 的"单位格点"上的分配。

## F. 图扩张法（Lichtman 的 graph expansion）
他走的路（Chowla 图上的扩张/谱隙）在 GRH 下做 quadratic 谱；能不能把"谱隙"的输入换成无条件的（比如只靠 Ramanujan 猜想？——那也是 GRH 型）。

## G. Green–Tao 的 transference principle
把素数换成 pseudorandom majorant；给的是"几乎每个 $N$"的结果——与已知的 Montgomery–Vaughan 同阶（还剩 $O(N^{1-\delta})$ 个例外）。
要"每一个"就必须把例外集清空。

## H. 从三元 Goldbach（已知）反推二元
三元（Vinogradov）已无条件。把 $N_0-p$（奇数）三元展开 ⇒ $N_0$ 是四素数之和；想降到二，就是 parity。

## I. 零点密度 / 除外集
即使 GRH 不可达，可否用零点密度估计 + "例外集"手法把 $F(N)$ 压成 $o(N)$？——跟已有的 $0.7479N$ 一个工法，难。

## J. 组合的 sum–product / 结构定理（Kelley–Meka 等）
若 $\{N_0-p\}$ 全合数 ⇒ 它们有结构（小素因子多）；用 sum–product 不行（这些不是乘法集）。

## K. 换问题：把"每个 N"变"给定的 N"——$F(N)$ 的个体估计
$F(N)$ 是个卷积的单个 Fourier 系数：$\in\ \frac1{2\pi}\int\widehat{L}(\alpha)\widehat{\mu}(\alpha)e(-N\alpha)d\alpha$。
能不能对**单个 $N$** 用 minor arc 的最好估计（已知的积/大筛）？——就是 major arc/minor arc 的经典分配。

## 结论性评估（先放在这）
这些里 **A（单类大筛）** 和 **B（反证 + 结构）** 是最有希望有新意的；C–K 均已有前人踩过的痕迹（见 `ATTACKS.md` 的常数与 ledge 记录）。
下一轮按 A、B 各写一个实质尝试（推死点）。

## 浅探：一条刚出现的、正对着 A 的文献

**Hexagon 2612.08760v1**（Brice Pouly，2026-12-26，provenance: OpenAI Codex/GPT-6）：
> 固定非零整数 $a$，$\eta=2^{-2^{52}}$，任意 $A>0$：
> $$\sum_{q\le x^{1/2+\eta},\ (q,a)=1}\max_{2\le y\le x}\Big|\pi(y;q,a)-\frac{\pi(y)}{\varphi(q)}\Big|\ll_{a,A}\frac{x}{(\log x)^A}.$$

**这是"固定类 $a$"的 BV 越过了平方根**（不只是全类平均）——正是我们"单类大筛"的想法在**素数**（Λ）侧的版本。
机制：$uvn\equiv a \pmod q$ 的 bilinear/trilinear Gowers 范数 + 谱论证 + 放大。

**对我们**：
1. 这是**未评议**的（AI 生成）稿件，且 $a$ 要求**固定**（我们的 $a=N$ 随 $N$ 变）。
2. 如果它站得住，说明"固定类"的 level $>1/2$ 是可攻的——给我们的单类 $a=N$（变的对尐）留下一线希望。
3. 我们的对象是 $\Lambda(n)\mu(N-n)$ 而非 $\Lambda(n)$；但"固定类"的放大/范数技术可以试。

### 读后评估（16:05）：定理 1.1 的 "fixed $a$" 用在哪

原文 §1（"How the four weights get onto one column"）：
> "For $M=N=Q=Y$ the number of possible pairs of columns is at most $O(Y^2L^2)$ **for fixed $a$**,
> whereas the count in the second square has scale $Y^2L^{3+o(1)}$. This difference pays for a third square..."

⇒ **固定性在"列对计数"那一步就用了**。我们的 $a=N\asymp x=Y^2$ **不是固定的**，这一步的计数会变（$\tau(a)$ 等），
所以不能直接套用。另：它做的是 $\Lambda$ 的分布（$uvn\equiv a$ 的三乘积），不是 $\Lambda(n)\mu(N-n)$ 这种 twisted 序列。

**结论**：2612.08760 是"固定类的 level $>1/2$" 的第一个指路牌，但**我们的单类（$a=N$ 变）+ $\mu$ 扭**两道都没过。
这一方向只能先记着（它可以作为 A 方向"做到哪一步"的参照）。**不改**对 A 的评估：仍是"最有希望"的那一条。

### A 方向的 2026-12 地图（16:20）

| 结果 | 对象 | 类 | level |
|---|---|---|---|
| BV（经典） | Λ | **全部**类（max over a） | $1/2$ |
| Pouly 2612.08760 | Λ | **固定 $a$** | $1/2+\eta$（$\eta=2^{-2^{52}}$） |
| Hexagon 2612.09014 / 2612.05578 | Λ | 固定类 | $1/2+2^{-2^{319}}$ / $0.50025$ |
| Pouly 2612.08650 / Zenodo 25668079 | 两个素数的乘积 | **任意**类（单位 $a_q$） | $1/2+1/900$ |
| GT 2022（Thm 1.3） | μ | triply well-factorable 权、固定 $a$ | $3/5$ |
| 2612.10116（Dai–Li） | Λ | well-factorable | $39/67$；triply 权 $5/8$ |
| 2612.09735 | 除数函数 | 固定类 | $1/2+10^{-8}$ |
| **我们要的** | $\mu$ | **类 $a=N$（随 $N$ 变）** | $>1/2$ ← **空白** |

**读法**：这个战场的主要技术进步是"把全体类换成固定类/任意类"。**对我们最关键的"变类 $a=N$ + $\mu$"仍是空白**
（Pouly 的"任意类"是对**两个变量的乘积** $mn\equiv a$，与我们一变量同余到 $N$ 的 $S_q=\sum_{m\equiv N(q)}\mu(m)$ 不同型）。

⇒ A 方向可继续：看 Pouly 的"arbitrary classes"技术是否能换成"单变量同余"; 或者接受"固定 $a$"版本能用于 **$a=N$ 只是 $O(1)$ 个**?
（我们的 $N$ 是变量，不是。）

## 浅探结果（16:25 UTC）：C–K 逐条

- **C. 函数域**：**Bender**（arXiv:0809.4381, 2008；版 2013; Mathematika）证：$\mathbb F_q[t]$ 的 monic 次数 $n$ 元素 = 两个不可约（次数 $n$ 与 $n-1$）之和，
 **只要 $q$ 大于只依赖 $n$ 的界**（或在足够大的扩张 $\mathbb F_{q^s}$ 里）。机制：函数域圆法 +"同时素性"判据。
 翻回 $\mathbb Z$：缺 $q\to\infty$ 这个参数；$\mathbb Z$ 圆法的 major/minor 正是我们缺的。
- **D. 熵 / 信息**：没有能给"每个 N"的定量形式的写法（熵只对"集合大小"说话，正撞 parity）。**暂搁**。
- **E. 自守谱大筛**：Blomer–Man 那种谱大筛是"全体类"形式；我们的"单类"没有谱表述（要把它变成谱量需先有 Kloosterman 型调和分析——那又是 A 的活）。
- **F. 图扩张（Lichtman）**：其 good-state tests 的输入是 GRH 下的二阶估计（det），无条件不成立（A56）。
- **G. Green–Tao transference**：给"几乎每个 $N$"（例外集 $O(N^{1-\delta})$），清不掉（和 Montgomery–Vaughan 同级）。
- **H. 三元 Goldbach（Vinogradov/Helfgott，已知）**：给"$N$ 是四个素数之和"（$N=2+p+q+r$），降到 2 个就是 parity。
- **I. 零点密度**：把 $|F(N)|$ 的下压属"全类平均"的工法，抵不过 parity。
- **J. sum–product / 结构**：$\{N_0-p\}$ 是"全合数"，属乘法结构，但 sum–product 式结论不处理其与素数的对应。
- **K. 单个 $N$ 的 minor-arc 估计**：就是这个问题的经典圆法（major/minor 分配）——不新。

**保留判断**：A（单类 $\mu$ 的 level $>1/2$）是唯一"有真进展、且不直接违反 parity 原理"的方向；其余多为已知墙。
