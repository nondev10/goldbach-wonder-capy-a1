# ROUND 26 REPORT — 2027-01-01 21:00 → 2027-01-02 12:00 北京（A68–A76）

## 1. 净状态（最紧的版本）

取 $U=V=N^{1/4}$（NOTES 6.30），Vaughan 分解 $F(N)=T_1-T_2+T_3+O(V\ln N)$：
- $T_1$（$d\le N^{1/4}$）：无条件 $\ll NL^{-A}$（BV + Abel）；
- $T_2$（$d\le U,k\le V$）：并成 $q=dk\le N^{1/2}$，系数 $c'_q\le N^{o(1)}$ 只依赖模 ⇒ BV 无条件 $\ll NL^{-A}$（尾段用 $|S|\le N/q$）；
- $T_3=\sum_{d>N^{1/4},k>N^{1/4},dk<N}\mu(d)\Lambda(k)\sum_{m<N/(dk)}\mu(N-dkm)$：**整段是缺口**（A71）。

⇒ 在 (B) 之外的一切都是无条件的，CBG 路线等价于**只这一个 $T_3$**。

## 2. 本轮攻击 (A68–A76)

| 编号 | 内容 | 结果 |
|---|---|---|
| A68 | $T_3=\sum_{h>N^{1/2}}c_hS(N;h)$（$c=\mu_{>U}*\Lambda_{>V}$） | 形状；"无条件段"空（A71 更正） |
| A69 | 按 $m$-层拆：$T_3=\sum_{m<N^{1/2}}\sum_{n\le N/m}c_n\mu(N-mn)$ | 唯一难段 = 平衡带 $m\in(N^{1/3},N^{1/2}]$；加权 BV 的说法撤回（A71） |
| A70 | 平衡带 $n$ 向 Cauchy–Schwarz | 对角 $\frac{N\ln N}{6\pi^2}$ 只给 $T\ll N^{5/6}$；非对角 = 不平衡线性型 μ-相关 |
| A71 | 自我更正 | $T_3$ 整段缺口（见 §1） |
| A72 | $\mu*\Lambda=-\mu\log$：$T_3(m)=S_{\rm all}-E_1-E_2+E_{12}$ | $S_{\rm all}$ = log-加权二元 Chowla（不平衡）；$E_1$ 模 $q=md$ 到 $N^{3/4}$；数值核对 $8.5\cdot10^{-14}$ |
| A73 | 试证 $d\le N^{1/2}$ 段（加权 BV） | $\ln n$ 项 ✓；$\Lambda_{>V}$ 项展开出模 $de$ 到 $N^{3/4}$，BV 失效 |
| A74 | 圆法/Parseval | $|F(N)|\le N\sqrt{\ln N}$ 平凡；目标只差一个 $\sqrt{\ln N}$ 的 saving |
| A75 | 平均 over $N$ | $F(N)=o(N)$ 对 a.e. $N$ **无条件**（MRT + Selberg 上界筛）；逐点才是墙 |
| A76 | 超 $1/2$ 级分布（黑盒） | $h\le N^{4/7-\varepsilon}$ 段可切；剩 $h\in(N^{4/7},N],\ m\le N^{3/7}$ |

## 3. 数值（全部可复跑）

- `bilinear_check.py 2000000 / 16000000` 全块：`bil_2e6_blocks.txt`、`bil_1.6e7_blocks.txt`。
  - O24：$DK>N/2$ 的块最小（$6.8\cdot10^{-4}$ vs 全局 $1.96\cdot10^{-3}$；$1.66\cdot10^{-4}$ vs $6.63\cdot10^{-4}$）。
  - O27：块间相消比 $28\times$（$2\cdot10^6$）→ $164\times$（$1.6\cdot10^7$）。
- `t3_check.py`（T1/T2/T3 分离，$U=V=N^{1/4}$）与 `t3_layers.py`（$d$-段）：数据在 `data/t3_check_2027-01-01.txt`、O25。
- `band_check.py`：平衡带 $S_m$ 像随机游走（均值 $0.4$–$0.47\sqrt{N/m}$），总和 $\sum S_m\sim N^{3/4}$ 的随机预期与观测相容（O26）。
- `h1_check.py 180000000`：max 3.668，mean 0.456（(H1) 序列 $10^4$–$1.8\cdot10^8$ 一直正常）。

## 4. 下一步（按优先级）

1. **平衡带**：$m\in(N^{1/3},N^{1/2}]$ 的 $S_m=\sum_{n\le N/m}c_n\mu(N-mn)$，
   $m\approx$ AP 长度（BV 边界外）。要么 dispersion/Kloosterman，要么走"块平均"（O27：逐块过强，块和才要紧）。
2. **$E_1$ 的大模 $\Lambda$-和**（模到 $N^{3/4}$）——A72/A73 的同一堵墙。
3. **加权 BV 的形式化**（T-A69a）：$w(n)=\ln n-\sum_{k\mid n,k\le V}\Lambda(k)$；A73 指出能否用 $de\le N^{1/2}$ 的重排归约。
4. 平均版（A75）已经无条件，不再算缺口。
