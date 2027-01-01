# 第十九方报告（2027-01-01 08:45–09:05 北京）：观察记录 + 假设 (H1)

按用户七条纪律执行：开工/收工看时间（00:45:15 → 01:05 UTC）；最后时段列了路线表（`ROUTES.md` R1–R10）并逐条标了试过的状态。

1. **`OBSERVATIONS.md`**（观察记录，不是证明）：
   - **O1d**：逐 $q$ 检验 (H1)（`scripts/h1_check.py`，$N=10^4\ldots4\cdot10^6$）：$\max|S_q|/\sqrt{N/q}\in[2.4,3.5]$，均值 0.481；
     分位数像半正态 $\times\sqrt{6/\pi^2}$；极值与 $0.78\sqrt{2\ln N}$ 同量级。
   - **假设 (H1)**：$|S_q(N)|\ll_\epsilon N^\epsilon\sqrt{N/q}$。**推出 (B) 在 $DK\le N^{1-\delta}$**（顶端块要 (C) 的换元）。
   - **O2**：$F(N)/\sqrt N$ 的分布：rms 3.03（$10^5$）/3.03（$10^6$）/3.05（$2\cdot10^6$）/3.09（$4\cdot10^6$）；
     随机模型 $\mathrm{sd}=\sqrt{\frac6{\pi^2}N\ln N}$ 的比值 $1.14\to1.04\to1.03\to1.018$；median 1.76–1.80。
   - 观察-猜想：$\mathrm{rms}F(N)\approx\sqrt{\frac6{\pi^2}N\ln N}$。
2. **重跑**：`bilinear_check.py 3000000` → 0.00232；`h1_check.py 1e6` → 3.333；`abel_check.py` 0 违规；`qtheta_check.py` ≤0.53。
3. **未完成**：`h1_check.py` at $6\cdot10^6,8\cdot10^6$（操作被 125 s 上限截断，无输出，不作数据）。
4. `AGENTS.md` §7 写入七条纪律；`ROUTES.md` R1–R10；`HANDOVER.md`、`scripts/data/README.md` 更新。
