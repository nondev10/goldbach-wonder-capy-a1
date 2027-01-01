# ROUND25_REPORT.md（2027-01-01 17:10 北京）

**时段**：10:02–11:02 UTC（17:02–18:02 北京）起床的命令"一小时"。

## 本轮做了

1. **读 Hexagon 2612.08760（Pouly）**：固定类的 BV beyond √x（η=2^{-2^{52}}）；断"固定 a 用在列对计数"——不适用于我们 a=N 变。记 IDEAS。
2. **读 Pouly 2612.08650 / Zenodo 25668079**：任意类双线性（两个素数乘积）水平 1/2+1/900；
   Thm 1.2 均方、Cor 1.3；**§2 说 Fouvry–Radziwiłł 型 dispersion 允许 $|a|\le X$**（O18）。
   与 (B) 的形状对照（A59）。
3. **Fouvry–Radziwiłł 1811.08672** "unbalanced convolutions"：level 1/2+1/66，须一因子极小 ⟹ 不 cover 我们 balanced 的块（O19）。
4. **Zenodo 24866936** "One residue class for almost all moduli up to x^{1-ε}"（无假设；目标 N 时 quasi-RH 下）及
   Karalis–Cleveland Zenodo 24832945（$N=p+aq$）；O20。
5. **A60**：top block（$q>N/2$）的 (B) = $\sum_{dk\in(N/2,N]}\mu(d)\Lambda(k)\mu(N-dk)$；O21 数值（$N=10^5,4\cdot10^5$）。
6. **NOTES 6.28**：$\sum_{n\equiv N(q)}\mu(n)\log n=-\sum_d\Lambda(d)M_q(Nd^{-1};x/d)$ —— (B) 的另一种换形。
7. `REPORT_2027-01-01.md`（当天总结）。
8. 数值：h1 @1.4e8 = max 3.634 (q=1215243), mean 0.480；bilinear $8	imes10^6$ = 1.16e-3；$\mu\log$ 恒等式数值核（2.5e-13）。
9. O22：2612.05578 撤稿；2612.09014 修正 Pouly 论证。

## 状态（一句）

$(U)/(B)\Rightarrow F(N)=o(N)$，$+EH_\mu(\theta'>1/2)\Rightarrow$ CBG。
外部文献（2026-12）在"$\Lambda$ 固定/任意类 level $>1/2$"上在推进；**我们需要的 $\mu$ 单类（$a=N$）仍空白**。

## 下轮（preliminary）

- 试 Karalis–Cleveland（quasi-RH）Bilinear at Goldbach target 的**无条件**部分（他们 $N−mn=a h$ 型）能否改进 (B)；
- 跟进 Pouly "arbitrary class" 的读后：能否提出"单变量同余"版本的问题；
- 把 O17–O21 的文献整理进 `DISTANCE.md` 的记分表。
