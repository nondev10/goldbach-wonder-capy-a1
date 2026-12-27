# 第七轮报告（2026-12-27 12:36:37 — 13:2x）—— 纯推导

**命令**：用户要求本轮"以推导为主"（陈景润式手算路线），最少 1 小时。

## 1. 本轮产出（按时间顺序）

| 时间 | 产出 |
|---|---|
| 12:36 | `AGENTS.md` §5：四条工作节奏规则（看时间 / 末段列路线并动手 / 不用 sleep / 每轮更新 AGENTS） |
| 12:37 | `STATE.md`：蕴含图 + 8 条 PROVED 表 + 条件定理表 + 三条定量距离 + 路线表 |
| 12:38 | `HL_AUDIT.md`：Huang–Li Thm 1.1 骨架逐行核对 |
| 12:39 | `CORE.md`：8 条自足命题；**命题 6.11′**（BV 版 $E(N)=c(N)N+O(N^{3/4}\ln^{1+B/2})$）；**命题 6.19**（GRH 下只到 $N\ln^2$） |
| 12:40 | 光滑权正交；短窗口（Huxley）；$\sum_{h\le H}C(h)$ 部分和非线性；Cantarini 2026 线索 |
| 12:44 | `NOTES 6.16`：Cantarini Thm 14 精确形式（带特征平滑平均主项 $\asymp N$） |
| 12:49 | 数据健康：修 168 处反斜杠→控制字符的损坏（`cee6aac`） |
| 12:51 | `A38`：无条件 $EH_\mu$ 的 Vaughan 尝试 → 死在三重相关 $(d,k,N-dk)$ |
| 12:53–12:58 | **文献突破**：LWW 2026（arXiv:2610.20242）Thm 1 无条件 $\sum_{n\le x}\Lambda(n)\mu(n+2)=o(x)$；**Remark 3：Quasi-RH 下 $h_1\asymp x$ ⇒ CBG（条件）**；`LWW_AUDIT.md` |
| 12:59 | `lww_check.py`：数值核对 $H_h(x)$ 小 $h$；$\sum_{p\le x}\mu(p+2)/\pi(x)$：$-0.0017$ @ $10^6$ |
| 13:00 | `NOTES 6.18` 文献地形（Hughes、Li–Liu、Hexagon 2612.01076） |
| 13:02 | `NOTES 6.19`：$\Lambda=\mu*\ln$ 路线对任何 $\Theta<1$ 只给 $N\ln^2$（quasi-RH 也不够）；`CORE` 命题 7′ |
| 13:07 | `NOTES 6.20`：Lichtman 2026 二点 Chowla 定量；对 $L^2$ 墙影响评估 |
| 13:11 | 更正 `docs/RESEARCH.md` 的旧错误（"GRH ⇒ CBG"）；`docs/REPORT.md` §7；`docs/WORLD_2026.md` |
| 13:14 | 复核：`parity_corr.exe` 的 $F(10^6)=71.22$, $F(10^8)=15306$；`parity_fft` ratio $0.827$ |

## 2. 数学上真正新的（本轮）

1. **命题 6.11′**：BV 版 $E(N)$ 渐近（对一切 $N$，不用 Siegel–Walfisz）。
2. **命题 6.19 / 6.19′**：$\Lambda=\mu*\ln$ + 类求和路线对**任何**零点自由半平面都只给 $N(\ln N)^2$ —— GRH 与 quasi-RH 都救不了。
3. **光滑权正交的统一形式** + 短窗口版。
4. **条件定理（文献）**：Quasi-RH ⟹ CBG（LWW Remark 3，注记未证）。
5. **A38**：无条件 $EH_\mu$ 的精确死点（三重相关）。
6. 反例数据：$\sum_{h\le H}C(h)$ 部分和非线性 ⇒ Chebyshev 漂移论证死。
7. **Cantarini Thm 14** 读法：带特征平滑平均 $\asymp N$ ⇒ 平均侧连 twisted 版也封死。

## 3. 诚实的结论

- CBG **仍未解决**；本轮没有给出无条件的证明。
- 最大的变化是**条件距离**：从 $EH+EH_\mu$ 缩到**一条一致零点自由半平面**（比 GRH 弱），但那条链经过一条**未证的文献注记**（LWW Remark 3）。
- 未完成的事（留给下一轮）：补 Remark 3 的细节；(Q$_\Theta$) 的推导已给梗概（`LWW_AUDIT` §8）。

## 4. 本轮文件清单

`STATE.md`, `CORE.md`, `HL_AUDIT.md`, `LWW_AUDIT.md`, `NOTES.md`(6.16–6.20), `ATTACKS.md`(A38),
`STAGE1.md`(6.12–6.15), `ROUTES.md`(第七轮), `SUMMARY.md`, `README.md`,
`docs/CLAIMS.md`(§10), `docs/WORLD_2026.md`, `docs/RESEARCH.md`(更正), `docs/REPORT.md`(§7),
`scripts/lww_check.py`, `HANDOVER.md`。
