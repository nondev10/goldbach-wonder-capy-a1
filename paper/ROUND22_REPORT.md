# 第二十二方（2027-01-01 09:47–10:47 北京）：在 (B) 上的一小时

用户：一小时内继续；每 10 分钟报时。

- **路线**：攻 (B)（最弱条件性输入，Vaughan 逐二进块双线性）。
- **强度审计**（`DISTANCE.md` §6）：(H2) 比 GRH 强；CBG 不含单 $S_q$ 控制 ⇒ (H2) 远强于 CBG。
- **文献定位**：Hooley 1975 的 BDH for μ（全类求和，$\frac6{\pi^2}NQ$）是定理（数值核对 0.945）；
  (H2) = 单类 BDH，无已知结果。GT 2022 Thm 1.3：μ 的 **level 3/5** 对 **triply well-factorable 权**（定义：任意三分拆的 triple 卷积，Maynard 2020）。
  我们的 $c_q$ 是固定 $(D,K)$ 的两重卷积、$|\Lambda|$ 不是 1-有界 ⇒ 直接套不上（ATTACKS A51）。
  BFI/Maynard 的 4/7、Pascadi 的 66/107 是素数的（不是 μ）。(`DISTANCE.md` §7 记分表)
- **尝试/死点**：A49（固定型两点 Chowla 逐项可用，$\sum_{k,l}$ 发散 $N^2/Q$）、A50（均匀性要求照三族现有结果都不够）、A51（GT 3/5 套用条件）。
- **观察**：O5 固定 $(k,l)$ 和 $\pm\sqrt Q$；O6 BDH 数值核对 + 单类 $T(Q)=2.03N$；O7 $\lambda$ 对照（$T_\lambda/N=12.59$，dyadic 0.68N 平）；
  $T(N)$ 到 $N=7\cdot10^6$（4.97，0.315）；h1_check 到 $N=1.5\cdot10^7$（max 3.95 不涨）。
- **回归**：`abel_check.py`（0 违规）、`qtheta_check.py` 通过。
