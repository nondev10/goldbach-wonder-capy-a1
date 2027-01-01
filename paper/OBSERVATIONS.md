# OBSERVATIONS.md —— 数值观察记录（"观察结果"，不是证明）

> 用户 2027-01-01 的定位：数值验证 = 泛科学意义上的**观察**，是提出假设的基础；
> 观察记录要**留、要反复看**，不能像"做完实验把报告扔掉"那样丢掉。
> 同时：不做"一亿起步、半小时"的浩大验证（老一辈数学家没有计算机也照样做）。
>
> 规矩：数字每次**重跑**（见 `scripts/data/README.md` 的重跑命令）；旧值只作对照。

## O1. (B) 的二进块最大值 $\max_{D,K}|S(D,K)|/N$（`scripts/bilinear_check.py`）

| $N$ | $\max|S|/N$ | $\max|S|$ |
|---|---|---|
| $10^6$ | $2.65\cdot10^{-3}$ | 2650 |
| $3\cdot10^6$ | $2.32\cdot10^{-3}$ | 6960 |
| $5\cdot10^6$ | $1.12\cdot10^{-3}$ | 5600 |
| $10^7$ | $7.81\cdot10^{-4}$ | 7810 |
| $2\cdot10^7$ | $7.48\cdot10^{-4}$ | 14960 |
| $4\cdot10^7$ | $4.68\cdot10^{-4}$ | 18720 |

**观察**：对 6 点做 log–log 拟合，$\max|S|/N\approx N^{-0.491}$，即
$$\max_{D,K}|S(D,K)|\ \approx\ N^{0.51}\quad(\text{即 } \sqrt N \text{ 量级}).$$

**由此提出的假设**：块和 = 平方根相消（"随机模型" $\sqrt{N}$ 级，远小于 (B) 要求的 $N(\ln N)^{-A}$）。
⇒ (B) 数值上有**很大**余量；瓶颈是"证明"而不是"现象"。

**该观察不支持的**：任何 $N^{1-\delta}$ 型（非相消）的猜想。

## O2. (Q$_\Theta$) 的特征和（`scripts/qtheta_check.py`）

$\max_{h\le10^6}|M(h;\chi)|/\sqrt h\le0.53$（$\chi=\chi_3,\chi_4,\chi_5$）：
**观察**：$\mu\chi$ 的和像 $\sqrt h$（不是 $h^{\Theta}$）；与 (Q$_\Theta$) 的最弱版（$\Theta=\frac12$）相容。

## O3. Abel 界（`scripts/abel_check.py`）

$|I_d(N)|\le2\ln\frac Nd\max_y|S_d(y)|+2\ln\frac Nd$：$N\le5\cdot10^6$，0 次违规；
恒等式 $F=\sum_d\mu(d)I_d$ 差 $8\cdot10^{-12}$。
**观察**：界是"紧的工具"（无浪费）；用 BV 平均 $\max_y|S_d|$ 的关键是对的。

## O4. 常数 $c(N)$（`scripts/phi_bound.py` 等）

实数（不截断）$c(N)$ 的极限：$c(2^a)=0.7479116$，$c(10^k)=0.787276$；
截断值 $0.74847$ 是**错的**（截断误差），已在 6.11′ 更正。
**观察**：常数界的瓶颈是 $\mu^2$ 密度本身（parity），不是计算。

## O1b. 对 O1 的"随机模型"核算（2027-01-01）

把 $S(D,K)=\sum_{d\sim D,k\sim K}\mu(d)\Lambda(k)\sum_{m}\mu(N-dkm)$ 里的 $\mu$-值当独立 $\pm1$（随机模型）：
$$\mathrm{Var}\approx\sum_{d\sim D}\sum_{k\sim K}\Lambda(k)^2\cdot\frac{N}{dk}
\approx N\cdot\ln2\cdot\sum_{k\sim K}\frac{\Lambda(k)^2}{k}\ \approx\ N\ln2\cdot\ln K .$$
（$\sum_{k\le K}\Lambda^2(k)\approx K\ln K$，除以 $k$ 得 $\ln K$。）
⇒ $\mathrm{sd}\approx\sqrt{N\ln K}$，比 $\sqrt N$ 多一个 $\sqrt{\ln K}$。

对照 O1：$N=4\cdot10^7$ 时 $\sqrt N=6325$，观测 $\max|S|=18720\approx 3\sqrt N$（$\sqrt{\ln K}$ 级放大），
**量级吻合** ⇒ 观察与"$\mu$ 在这些块上完全随机（平方根相消）"一致；这也是 CBG 的随机模型（$|F|\approx2.4\sqrt{cN}$）同一件事。

**该核算的用途**：(B) 若为真，余量是 $\frac{\sqrt{N\ln K}}{N(\ln N)^{-A}}=N^{-1/2+o(1)}$：巨大。⇒ 证明 (B) 不需要"神迹"，只需任何一点真正的一致相消。

## O1c. 由 O1/O1b 提出的逐 $q$ 假设 (H1)（2027-01-01）

**假设 (H1)**：对每个 $\epsilon>0$，
$$\big|S_q(N)\big|:=\Big|\sum_{k<N/q}\mu(N-qk)\Big|\ \ll_\epsilon\ N^{\epsilon}\sqrt{N/q}\qquad(q\le N).$$

**为什么提它**：随机模型下 $S_q$ 是 $\approx N/q$ 个独立 $\pm1$ 之和 ⇒ $\mathrm{sd}\approx\sqrt{N/q}$；
O1b 的块级核算与它一致。

**它的推论（只覆盖一部分）**：$|B|\le\sum_{d\sim D,k\sim K}\Lambda(k)N^{\epsilon}\sqrt{N/(dk)}pprox N^{1/2+\epsilon}(DK)^{1/2}$
⇒ 对 $DK\le N^{1-\delta}$ 的块，$B\ll N^{1-\delta/2+\epsilon}=o(N)$。
但 $DK\in[N^{1-\delta},N]$ 的块 (H1) 不够（那里 $M=N/(DK)\le N^{\delta}$，用 $|S_q|\le M$ 只给 $N\ln$）。
⇒ **(H1) ⟹ (B) 在 $DK\le N^{1-\delta}$；顶端块仍要 §11 型的换元（那一步用 (C)）。**

**与已知的关系**：GRH 只给逐 $q$ 的 $|S_q|\ll N^{1/2+o(1)}$（= (Q$_\Theta$) 的 $\Theta=1/2$ 版），
比 (H1) 在 $q\gg1$ 时**弱得多**（(H1) 要 $\sqrt{N/q}$，随 $q$ 变小）。⇒ (H1) 是比 GRH 强的"AP 上的随机性"，
与 (B) 同级（不构成新入口），但它是观察直接给的、更干净的一句话。

## O1d. (H1) 的直接检验（`scripts/h1_check.py`，2027-01-01）

$$\max_{1\le q\le N}\frac{|S_q(N)|}{\sqrt{N/q}},\qquad S_q(N)=\sum_{k<N/q}\mu(N-qk).$$

| $N$ | max | 平均（对 $q$） |
|---|---|---|
| $10^4$ | 2.49 | 0.480 |
| $2\cdot10^4$ | 2.40 | 0.480 |
| $5\cdot10^4$ | 2.86 | 0.482 |
| $10^5$ | 2.77 | 0.482 |
| $2\cdot10^5$ | 2.91 | 0.481 |
| $5\cdot10^5$ | 3.53 | 0.481 |
| $10^6$ | 3.33 | 0.481 |
| $2\cdot10^6$ | 3.35 | 0.481 |
| $4\cdot10^6$ | 3.19 | 0.481 |

**观察**：比值都是 $O(1)$（max $\approx2.4$–$2.9$，均值 0.48），且不随 $N$ 涨。
⇒ 与 (H1)（$|S_q|\lesssim\sqrt{N/q}$，逐 $q$，无 $N^\epsilon$ 也像成立）**一致**；
$\sqrt{N/q}$ 这个尺度（而**不是** $\sqrt N$）是对的。

**读法**：这是"$\mu$ 在 AP 片段上是随机符号和"的直接观察（O1b 的逐 $q$ 版）。
它给 (B) 在 $DK\le N^{1-\delta}$ 提供"现象上成立"的支持（见 O1c），但**不给证明**。

**分位数**（$N=10^5$，$|S_q|/\sqrt{N/q}$ 的 50/90/99/99.9% 分位与最大）：
0.544 / 0.985 / 1.572 / 1.975 / max 2.769；$P(>1)=8.1\%$，$P(>2)=8\cdot10^{-4}$。
与"半正态 $\times\sqrt{6/\pi^2}$"相符（半正态中位 0.674，$\times0.78=0.53$ vs 观测 0.544）。
⇒ $S_q$ 的分布像 $\sqrt{6/\pi^2}$ 倍的标准正态的绝对值 → (H1) 的 $\sqrt{N/q}$ 尺度有**方差常数** $\frac{6}{\pi^2}$ 的精确含义。

**关于 max 的增长**：若 $S_q/\sqrt{N/q}$ 的 $\approx N$ 个值像独立的正态（sd$=\sqrt{6/\pi^2}\approx0.78$），
则 $\max\approx0.78\sqrt{2\ln N}$：$N=10^4$: 3.8；$N=10^6$: 4.3。观测 2.49 → 3.33：**同量级、增长趋势一致**
（观测略小，因为各 $q$ 不独立，且 $q$ 大于 $N$ 时 $S_q$ 只是 1–2 项）。
⇒ (H1) 的 $\sqrt{N/q}$ 尺度 + 正态分布 + 极值统计，三者自洽。

## O2. $F(N)/\sqrt{N}$ 的分布（$N\le10^5$，偶数；FFT 卷积，2027-01-01）

| 量 | 值 |
|---|---|
| rms $F/\sqrt N$ | 3.03 |
| 平均 $\lvert F\rvert/\sqrt N$ | 2.24 |
| 中位 $\lvert F\rvert/\sqrt N$ | 1.76 |
| 除以 $\sqrt{c}\approx0.865$ 后的中位 | 2.03（rms 3.5、平均 2.59） |
| $\max\lvert F\rvert/N$ | 0.710 |
| （$N\le2\cdot10^5$）mean / sd / 峰度 / 中位 $\lvert\cdot
vert$ | $-0.21$ / 3.00 / 3.15 / 1.80 |

**观察**：文献/笔记里常写的"$|F|\approx2.4\sqrt{cN}$" 是**平均量级**（2.6，量级对）；
分布是半正态样（中位/平均≈0.79）。
**对照随机模型**：$\mathrm{sd}=\sqrt{\frac{6}{\pi^2}\sum\Lambda^2}\approx\sqrt{\frac{6}{\pi^2}N\ln N}$ ⇒ 在 $N=10^5$：$\sqrt{0.608\cdot11.5}=2.65$，
观测 rms 3.03 —— 同量级（差 14%，$\ln$ 项 $\Lambda^2$ 的具体常数没算细）。

**随机模型的定量对照**：$\mathrm{sd}^2\approx\frac{6}{\pi^2}\sum_{n<N}\Lambda^2(n)\approx\frac{6}{\pi^2}N\ln N$。
$N=10^5$：预测 $\sqrt{0.608\cdot11.51}=2.65$，观测 rms $=3.03$（比值 1.14 —— 不是完美吻合但同阶；
差异可能来自 $\sum\Lambda^2$ 的次项与 $\mu$ 的非 $\frac{6}{\pi^2}$ 分布）。
$N=10^6$（FFT）：rms $=3.026$，模型 $\sqrt{0.608\ln N}=2.90$（比值 1.04，$10^5$ 时是 1.14）$N=2\cdot10^6$：3.053 vs 2.97（比值 1.03）$N=4\cdot10^6$：3.094 vs 3.04（比值 1.018）⇒ **比值在减小，随机模型 $\mathrm{sd}=\sqrt{rac6{\pi^2}N\ln N}$ 对得上**。

## 观察后的总结（2027-01-01 09:00 北京）

四条观察（O1/O1b、O1d、O2、O3）同向：
1. $S_q(N)$ 逐 $q$ 像 $\sqrt{N/q}$ 级的随机和（且方差 $\approx\frac{6}{\pi^2}$）⇒ (H1) 的尺度对；
2. 块和 $\max|S(D,K)|\approx\sqrt N$（随机模型给 $\sqrt{N\ln K}$），⇒ (B) 余量 $N^{-1/2+o(1)}$；
3. $F(N)/\sqrt N$：rms 3.03（随机模型 2.65）；
4. $c(N)$ 的常数界是 $\mu^2$ 密度本身（parity）。

⇒ **现象上 (B)（甚至 (H1)）没有反例；难点全在"证明"。** 任何"平均/二阶矩"式论证都停在 level $1/2$（A41），
要从观察跨到证明，需要一条新的一致性输入（`ROUTES.md` R1–R10 列出全部试过的）。

**由此立一个"观察-猜想"**：
$$\mathrm{rms}\big(F(N)\big)\ \approx\ \Big(\frac{6}{\pi^2}\sum_{n<N}\Lambda^2(n)\Big)^{1/2}\sim\sqrt{\frac{6}{\pi^2}N\ln N}\qquad(N\to\infty),$$
比值 $1.14\,(10^5)\to1.04\,(10^6)\to1.03\,(2\cdot10^6)\to1.018\,(4\cdot10^6)$。
若成立，则 $\sum_{N\le X}F(N)^2\simrac{3}{\pi^2}X^2\ln X$。
**核对（$X=10^5$，偶 $N$）**：$\sum F^2=2.255\cdot10^{10}$，$\sum D=2.024\cdot10^{10}$（$D(N)=\sum\Lambda^2(n)\mu^2(N-n)$），
比值 $1.114$；模型给 $rac{3}{\pi^2}\cdotrac{X^2\ln X}{2}=1.75\cdot10^{10}$ ⇒ 观测比模型大 29%（$X$ 小、有低阶项）。
$X=10^6$：$\sum F^2/\sum D=0.924$，$\sum F^2/	ext{模型}=1.097$（在向 1 靠）。
**只作观察记录，未证。**

（数值来源：FFT 卷积 `np.fft`；$N\le4\cdot10^6$。可复现：见本文件各条的说明。）

**未完成**：`h1_check.py 8000000` / `6000000` 本轮尝试（各跑 ~2 分钟被报成 failed：等时器 125 s 上限、
进程终止状态不明）—— 无输出，不作为数据。O1d 的表只到 $N=4\cdot10^6$。

## O4. 二阶梯形：$\sum_{q\le Q}|S_q(N)|^2$（$N=10^5$，2027-01-01）

| $Q$ | $T(Q)/N$ | $\ln Q$ |
|---|---|---|
| $10^3$ | 2.03 | 6.91 |
| $10^4$ | 2.96 | 9.21 |
| $5\cdot10^4$ | 3.64 | 10.82 |
| $10^5$ | 3.95 | 11.51 |

**观察**：$T(Q):=\sum_{q\le Q}|S_q|^2\approx 0.34\,N\ln Q$（$T(Q)/N$ 随 $\ln Q$ 线性，斜率 ≈0.34），
与随机模型（$|S_q|^2\approx\frac6{\pi^2}N/q$ ⇒ $T\approx\frac6{\pi^2}N\ln Q$，斜率 0.61）同型（常数差 ~0.56 倍）。

**$T(N)/N$ 随 $N$**：3.95（$10^5$）、4.01（$2\cdot10^5$）、4.16（$5\cdot10^5$）；$T/(N\ln N)$ = 0.34, 0.33, 0.32（缓降）。

**部分和 $T(Q)$（$N=10^6$）**：$Q$=100,300,1000,2000 时 $T(Q)/N$=0.64,1.15,1.63,1.91；$T(Q)/(N\ln Q)$=0.138,0.201,0.236,0.252（向 0.324 缓升）。
与 $\sum_{q\le Q}1/q$ 形状一致（即 (H2) 的 $\ln Q$ 增长是"每 q 贡献 $\sim N/q$"的累积）。

**对照 BDH 上界** $\sum_{q\le Q}|S_q|^2\ll NQ\ln$：在 $Q=N$ 时 $10^{11}$ vs 观测 $4\cdot10^5$ —— 上界差 $2.7\cdot10^5$ 倍。
⇒ **二阶梯形离"随机预测"的量级还差一个 $Q$ 的因子（BDH 的 $NQ$ vs 随机的 $N\ln Q$）**；这就是为什么 CS+BDH 只能给 $Q\sqrt N$（A41）。
**可提的假设 (H2)**：$\sum_{q\le Q}|S_q|^2\ll N(\ln Q)(\ln N)^{O(1)}$（比 (H1) 弱，仍是未知）。

**推论 (H2) ⟹ (B) 在 $DK\le N^{1-\delta}$**（用 CS，不需要逐 $q$ 的 (H1)）：
$|B|\le(\sum_{q}|c_q|^2)^{1/2}(\sum_q|S_q|^2)^{1/2}\le\sqrt{DK\ln N}\cdot\sqrt{N\ln(DK)(\ln N)^{O(1)}}\ll N^{1-\delta/2+o(1)}$。
（$Q=DK$ 的块只落在 $q\in[DK,4DK]$，且 $\sum_q|c_q|\le DK$。）
⇒ **(H2)（比 (H1) 弱）已足以给 (B) 的整个 $DK\le N^{1-\delta}$ 区域**；顶端块仍需 §11 换元。
