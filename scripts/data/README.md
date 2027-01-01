# scripts/data —— 落盘的数值产物（索引）

每个文件都记录它支撑哪个文档 / 哪个命题；重跑命令写在同目录或对应 `scripts/*.py` 里。

| 文件 | 产生者 | 支撑 |
|---|---|---|
| `h1_check_2027-01-01.txt` | `h1_check.py <N>` | (H1) 检验：$\max_q|S_q|/\sqrt{N/q}$、均值（`paper/OBSERVATIONS.md` O1d） |
| `bilinear_rerun_2026-12-31_2027-01-01.txt` | `bilinear_check.py <N>`（$N=10^6$ 到 $4\cdot10^7$） | (B) 二进块 $\max|S|/N$ 的重跑值（`CONDITIONAL.md` §8、`MANUSCRIPT.md` §4、`ROUND16_REPORT.md`） |
| `parity_fft_1e6/4e6/8e6/16e6.txt` | `parity_fft.py` | $\sum_{N\le X}F(N)^2$ 与对角 $D(N)$ 的比较（命题 6.10 的数值表） |
| `parity_cum_1e7.csv` | `parity_fft.py` / 累计版 | $|S(X)|/X^2$ 等归一化（6.10 附近） |
| `parity_corr_1e9.csv` | 1e9 尺度的相关（FFT） | 平移相关的对角线预测被否证（6.8e） |
| `parity_split_4e6/8e6.txt` | `parity_split.py` | $F$ 的拆分/分布 |
| `phi_bound_4e6.txt` | `phi_bound.py` | $c(N)$ 常数（$0.74847$ 是截断值，真值 $0.7479116$）与 $E(N)$（6.11′） |
| `eh_mu_65536.txt` | `eh_mu_check.py` | $EH_\mu$ 的数值画像 |
| `barnes_check_1e6.txt` | `barnes_check.py` | $\Phi(s)$ 的 Barnes 卷积主项（命题 6.12） |
| `sums_1e9.csv`, `rn_1e9.csv`, `sumr_1e9.csv` | `ternary_check.py` 等 | 三元/素数和的表（`docs/CLAIMS.md` 较早的条目） |

**说明**：`bilinear_rerun_*.txt` 是 2026-12-31～2027-01-01 两轮里**重跑**的值（$N=10^6,3\cdot10^6,5\cdot10^6,10^7,2\cdot10^7,4\cdot10^7$），
全部与 `CONDITIONAL.md` §8 记录的旧值一致（见文件内注释）。

- `TN_2027-01-01.txt` — $T(N)=\sum_{q\le N}|S_q(N)|^2$ 的测量（$N=10^5\ldots10^7$）、二进块、对角 $D(Q)$、类平均 $C_d$、$\lambda$ 对照、Hooley BDH 核对。
  用途：(H2)/单类 BDH 的数值靶；产生脚本：内联 python（见文件头注释）；时间 2027-01-01 UTC 01:04–02:06。
