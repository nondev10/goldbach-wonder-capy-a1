# DISTANCE.md —— 我们离哥德巴赫猜想有多远（量化总表，2026-12-31）

> 每一个数字都可复现（脚本在 `scripts/`）；每条路线都给出「已知最强 / 目标 / 差多少」。

## 0. 唯一目标量

$$\mathrm{CBG}\iff F(N):=\sum_{n<N}\Lambda(n)\mu(N-n)=o(N)\iff \inf\{c:|F(N)|\le cN\ \text{最终}\}=0 .$$
（第一个 ⇔：Huang–Li，CITED；后面是定义。）

## 1. $F(N)$ 的当前状态

| 量 | 值 | 出处 |
|---|---|---|
| 无条件逐点上界 | $|F(N)|\le c(N)\,N+O(N^{3/4}(\ln N)^{1+B/2})$，$c(N)=\prod_{p\nmid N}(1-\frac1{p(p-1)})\le0.7479116$ | 命题 6.11′（BV） |
| 实测 $\lvert F(N)\rvert/N$ | $N=10^6$：$7.1\cdot10^{-5}$；$N=10^8$：$1.5\cdot10^{-4}$；$N=10^9$：$1.46\cdot10^{-4}$ | `parity_corr.c` |
| 实测 $\lvert F(N)\rvert/\sqrt{c(N)N}$ | $\approx2.4$（$N\le1.7\cdot10^7$ 全部） | `parity_fft.py` |
| 目标 | $=o(N)$，即 $c\to0$ | — |

**距离（常数版）**：$0.7479\to0$；**距离（尺度版）**：现状是 $O(\sqrt{N\ln N})$ 量级，目标是 $N\ln^{-A}$ 量级 —— 差一个 $\sqrt N$ 的**结构相消**。

## 2. 每条路线的「差多少」

| 路线 | 已知最强 | 目标 | 缺口（定量） | 状态 |
|---|---|---|---|---|
| **A. 常数 $c(N)$ 改进** | $0.7479116$ | $0$ | 需要一个 $>$"$\mu^2$ 密度"的符号输入（parity 本身） | 无入口 |
| **B. 双线性 (B)**（`CONDITIONAL.md` §7） | 数值 $\max|S|/N$：$5.6\mathrm{e}{-3}\,(10^5)\to1.1\mathrm{e}{-3}\,(5\cdot10^6)\to7.8\mathrm{e}{-4}\,(10^7)\to7.5\mathrm{e}{-4}\,(2\cdot10^7)\to4.7\mathrm{e}{-4}\,(4\cdot10^7)$ | $\ll(\ln N)^{-A}$ | CS 试证死在非对角两线性型 $\mu$-$\mu$ 相关（A39） | **主线** |
| **C. $EH_\mu$（Huang–Li）** | BV 给 level $1/2$ | $\theta'>1/2$ 且再省 $N^{-1/4}$（随机模型 $N^{(1+\theta')/2}\sqrt{\ln N}$） | 差 $N^{1/4}$（结构相消） | 缺口 |
| **D. quasi-RH ⟹ CBG** | (Q$_\Theta$) 引理已证；LWW §2,3,5 可换 | 补 LWW §4（$h=-N$） | 一步未做（唯一缺口） | 条件链 |
| **E. 例外集 $E(X)$** | 无条件 $X^{7/12+\varepsilon}$；GRH $X^{1/2+\varepsilon}$；quasi-RH $X^{1/2}(\log X)^{100}$ | $0$ | 从"个数"到"每个" | 无入口 |
| **F. 短区间** | RH+对相关：$H\ge C(\ln x)^2$；无条件地板 $\log\log x$（BSP 的 $\Omega$） | $H=O(1)$ | 差 $(\ln x)^2$ 或 $\log\log x$ | 关闭（Prop 6.7） |
| **G. $L^2$/大筛** | = 全平移 Chowla（Prop 6.10）；**固定**位移的 Chowla 已是定理（Lichtman 2026） | 对 $h$ 一致到 $X$ | 差一致性 | 墙 |
| **H. 平均侧** | 完全解决：$\sum F(N)w(N)=o(X^2(1+V))$ | — | 无 | 完成 |
| **I. 三元切片 / 整除类 / sup 型** | 已形式否证 | — | — | 关闭 |
| **J. (D$_\mu$)$^{\rm ref}$** | 原版被两行形式否证；精化版未否证 | — | — | **路线图最末** |

## 3. 三条"定量距离"（决定瓶颈在哪）

1. **$EH_\mu$**：随机模型 $N^{(1+\theta')/2}\sqrt{\ln N}$ vs 要求 $N(\ln N)^{-A}$ ⇒ 配 BV 需 $\theta'>1/2$，并**比随机再多省 $N^{-1/4}$**。
2. **逐点常数**：$c\le0.7479$ vs 真相 $2.4/\sqrt N$ ⇒ 差 $\sqrt N$。
3. **短区间**：$H\ge C(\ln x)^2$ vs $H=2$ ⇒ 差 $(\ln x)^2$；无条件地板 $\log\log x$。

## 4. 一句话

**最接近的一条路**：quasi-RH 经 LWW 的 Remark 3 到 CBG，只要补 LWW §4 在 $h=-N$ 的复算（(Q$_\Theta$) 已证、其余步骤已核对）；
**最实在的无条件难点**：一个长度 $\asymp N$ 的位移上的双线性相消 (B)（= 三重相关，等价于"$\mu$ 在 AP 的一致分布"超过 level $1/2$）。

## 5. 重述（2026-12-31 纸笔）：目标 = 一个位移与量级同阶的两点 Chowla 和

NOTES 6.21 给出（PROVED）
$$F(N)=\ln(N/2)\,C(N)+O(N^{1/2}\ln N),\qquad C(N):=\sum_{n<N}\mu(n)\mu(N-n),$$
故 $\mathrm{CBG}\iff C(N)=o(N/\ln N)$。于是上表的"目标"可以全部改写成同一个两难的形式：
$$\sum_{n<N}\mu(n)\mu(N-n)\ \overset{?}{=}\ o\!\left(\frac N{\ln N}\right).$$
- 位移固定（$h=1$）的版本 2026 年是定理（Lichtman：$\ll xL^{-1+\varepsilon}$，Hughes：同上，均**固定**型）；
- 位移 $h=N$（与量级同阶）是本节的全部缺口；MRT / Lichtman–Teräväinen 的"$h$ 平均"定理给不出单个 $h$。
- (B) ⟸ (C)（一致两点 Chowla，`CONDITIONAL.md` §11）也是同一个 $C(N)$ 的推广（$X=N$、斜率 1 时自指）。

**本轮新增的墙（A42）**：quasi-RH 的 (Q$_\Theta$) 经特征正交只给 $|S_q|\le N^\Theta$，被 BV 压住 ⇒ 不能给出 level $>1/2$。
