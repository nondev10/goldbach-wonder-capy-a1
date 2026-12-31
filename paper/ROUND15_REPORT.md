# 第十五轮报告（2026-12-31 22:37–，纸笔轮）

用户批评"数值验证太多"，要求以纸笔推导为主、不许 `sleep`。本轮全程手推 + 一处小数值核对，
结果有三类：**真命题**、**更正**、**撤回**。

## 1. 成立的东西

| 条目 | 内容 | 状态 |
|---|---|---|
| 引理 2 (Q$_\Theta$) | quasi-RH(Θ) ⇒ 短特征和 $\ll H^{\Theta+\eta}\log^2$；**Perron 分母已修正**（原文误写 $\frac{H^s}{s-it}$） | PROVED（修正后） |
| 加权 BV（`CONDITIONAL.md` §9） | $\sum_{q\le Q}\tau(q)\max_y|S_q(y)|\ll_A NL^{-A}$；一行：经典 BV for μ + $\tau(q)\ll_\epsilon q^\epsilon$ 吸收 | PROVED（原 CITED-STANDARD） |
| 定理 3（§11） | 一致两点 Chowla (C) ⟹ (B) ⟹ CBG（对 $d$ 的 CS + 小 $K$ 块换元 $n=eu$） | PROVED（条件性） |
| NOTES 6.23 | $I_1(N)=o(N)$ 无条件（PNT）；$\mathrm{CBG}\iff\sum_{d\ge2}\mu(d)I_d(N)=o(N)$ | PROVED |
| 恒等式 | $(\mu*\Lambda)(n)=-\mu(n)\ln n$ | PROVED（此前符号写错） |

## 2. 更正（数值核对抓出来的）

1. **Vaughan 恒等式**（§7）：第三项的和对 $k>V$，不是 $k\le V$；$n\le V$ 时多一边界项 $O(V\ln N)$。
   $U=5,V=7,N=300$：修正后除 $n\le V$ 的 5 个值外全对；$F-T_1+T_2-T_3=\ln 10$ 恰是边界项。
2. **(B) 的范围**：$D,K\ge1$（原写 $D,K\ge N^{\delta}$，但 $T_2$ 含小 $D$/小 $K$ 块）。定理 2 结论不变。
3. §3 常数：$T_w(N)\ge\frac N4(\ln2+1)\approx0.423N$（旧稿 0.85N，差因子 2）；§3 还有一段 `\f`/`\n` 吃字的乱码，已修。

## 3. 撤回（本轮唯一的"新定理"，两处错）

曾写 $(\mu*\Lambda)(n)=\mu(n)\ln n$ 并"推出"
$F(N)=\ln(N/2)C(N)+O(N^{1/2}\ln N)$、$\mathrm{CBG}\iff C(N)=o(N/\ln N)$（$C(N):=\sum_{n<N}\mu(n)\mu(N-n)$）。

**错**：符号应为 $-\mu(n)\ln n$；且 $\sum_{dk<N}\mu(d)\Lambda(k)\mu(N-dk)\ne F(N)$。
数值反例（$N=200$）：$F=-7.411538$，$\sum_{n<200}\mu(n)\ln n\,\mu(200-n)=-37.461839$，
$\sum\mu(n)\mu(200-n)\ln(200n-... )=-541.62\ne2F$。已撤回并改掉 8 处引用。
（结论：**$C(N)$ 与 CBG 的关系目前是未知**，不能声称等价。）

## 4. 新的死点（ATTACKS）

- **A42**：(Q$_\Theta$) 经特征正交给 $|S_q|\ll N^{\Theta+\eta}$；$\Theta\ge\frac12$ ⇒ 被 BV 完全压住，不能换出 level $>1/2$。
- **A43**：(C) 归约的收尾；注明 (C) 含 $C(N)$ 的界（与 CBG 关系未知）。
- **A44**：Guo（arXiv:2608.23500v5）的"沿等差数列 Fourier 均匀性"（APF）用不上：需对起点 $y$ 平均，且 $h\le e^{L^\eta}$。

## 5. 新文献

- **Guo 2026-12**：$h\le x$ 的对数加权两点相关 $\ll L(\log h)^{-c_*}$（例外集密度 $O_A(L^{-A})$）；
  以及 $h\le e^{L^\eta}$ 的沿等差数列 Fourier 均匀性（对 $y$ 平均）。方向是 correlation（$\lambda(n)\lambda(n+h)$），
  与我们的 reflection（$\lambda(n)\lambda(N-n)$）不同型 ⇒ 对 CBG 目前无直接用。

## 6. 本轮教训（写死）

**任何恒等式写进手稿前，先用 $N=200$ 的小值直接算一遍。** 本轮 6.21 的符号错与 §7 的 Vaughan 错，
都是这样被抓住的（也说明小数值核对有它的位置，虽然证明不靠它）。

## 7. 提交

`git log 122d440..HEAD`：20 次提交（本轮）。主要文件：`CONDITIONAL.md`（§2.1/§3/§7/§9/§11）、`NOTES.md`（6.21 撤回、6.22、6.23）、
`ATTACKS.md`（A42–A44）、`DISTANCE.md`（§5 撤回）、`LWW_AUDIT.md`（10.2）、`docs/CLAIMS.md` §11、`HANDOVER.md`、`AGENTS.md`、`../BOARD.md`。

## 8. 下一轮可做（按性价比）

1. **LWW §4 在 $h=-N$ 的复算**：需要 §4.4 的 $\det T=2$ 变换换成 $\det T=N$ 的退化版（$p\mid N$ 处退化 = 局部因子 $V_i(N)$）。
   门槛高，但它是"条件链"唯一缺口。
2. **(C) 的可证片段**：试证 $c_iX\le N^{1-\delta}$ 的短程一致两点 Chowla 是否有素筛/大筛入口。
3. **Guo 的 APF 定理（Thm 1.5）**：看是否有"固定起点"版本（或能否把 $y$-平均搬到"对 $N$ 局部平均"）。
4. **对 (B) 用 dispersion / 二次矩的别的写法**（A41 已证 level-$1/2$ 边界，但 dispersion 未必等价于 BDH）。

## 9. 本轮做过的核对（供将来复查）

- `scripts/abel_check.py`（$N=2\cdot10^5$）：$F=\sum_d\mu(d)I_d$ 差 $8.2\cdot10^{-12}$；Abel 不等式 0 违规。
- `scripts/qtheta_check.py`：$\max_{h\le10^6}|M(h;\chi)|/\sqrt h\le0.53$。
- 新恒等式 6.24：$\max_{N\le8000}|F(N)+\sum_d\ln d\mu(d)S_d(N)|=2.3\cdot10^{-13}$。
- 6.23：$N=20000$ 时 $I_1(N)=216.51$（$I_1/N=1.08\cdot10^{-2}$）。
- §7 分解：$N=300,U=V=5$ 时 $F-T_1+T_2-T_3=\ln10$（= 边界项 $\sum_{n\le V}\Lambda(n)\mu(N-n)$）。
- 6.21 的反例：$N=200$：$F=-7.411538$，$\sum\mu\ln n\mu=-37.461839$，$\sum\mu\mu\ln(n(N-n))=-541.6217$。
- 6.10（$\sum F^2$ 恒等式）与 6.17：抽检通过。

## 10. 一条未完成的重跑（诚实记录）

`scripts/bilinear_check.py 10000000` 在本轮试图重跑（预计几分钟）但没有在会话窗口内跑完（被计时器中断，**无输出**）。
文档里 §8 的旧数字（$N$ 到 $4\cdot10^7$）不变（它们来自之前的运行，脚本在 `v1/scripts` 可复现）。
改跑 $N=10^6$：`max |S|/N = 2.65e-3`（§8 记 $2.7\cdot10^{-3}$）；$N=3\cdot10^6$：`2.32e-3`（§8 记 $2.3\cdot10^{-3}$）—— 一致。
