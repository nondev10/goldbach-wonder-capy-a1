# ROUND24_REPORT.md（2027-01-01 14:16 北京 / 06:16 UTC）

## 本轮（第 24 轮）做了什么

1. **独立复核「GRH ⟹ CBG」** → 新文件 `VERIFY_GRH_IMPLIES_CBG.md`：
 - 恒等式 $F(N)=\sum_{p<N}\ln p\,\mu(N-p)+\sum_{k\ge2,p^k<N}\ln p\,\mu(N-p^k)$，数值四点验 $\le3\cdot10^{-12}$；
 - 部分求和 $\sum_{p<N}\ln p\,\mu(N-p)=\ln N\,\Sigma(N)+O(N/\ln N)$（无条件）；
 - 代入 Lin Thm 1.2 ⟹ $F(N)=o(N)$ ⟹ Huang–Li ⟹ CBG。
 - **已读原文**：K. Lin, Zenodo doi:10.5281/zenodo.24635814, Theorem 1.2。
2. **数值 sanity**：$\max|\Sigma(N)|/(\pi(N)L^{-1/2})=0.161$（$N\le10^6$）；
 $C_N=\sum_{a<N}\mu(a)\mu(N-a)$ 在 $N\le2\cdot10^5$ 上 $|C_N|/(N/\ln N)\le0.076$（对 Lin Thm 1.1）。
3. **时间线与重复度自查** → `OVERLAP_2027-01-01.md`；README 加「现状」注记。
4. **数值流水**：`h1_check` 完成 $N=6\cdot10^7$（max 3.568, q=701531, mean 0.471）与
 $N=8\cdot10^7$（max 4.106, q=1403199, mean 0.481）；写入 `OBSERVATIONS.md` 表 + `scripts/data/`。

## 认账

- 本轮**没有**新的证明尝试（上一轮 A51 是最后一次；(B) 的墙未动）。本轮性质是复核 + 记账。
- 「GRH ⟹ CBG」不是本仓库成果；我们的 (B)/(U)/(C) 链是独立的、无零点假设的条件链。

## 下一步（给后来者）

1. 若接受 Alpöge 的 Lean GRH + Lin Thm 1.2，则 CBG 已（条件性地）解决；此时本仓库的继续投入只能是
 (a) 核 Lin 的证明（65 页/36 页 PDF + Lean 证书）
 (b) 把 (B) 的无条件证明当独立问题。
2. (B) 的已知区域：$DK\le N^{1/2}$ 无条件（BV）；GT Thm 1.3 可能把 $DK\le N^{3/5}$ 的无条件区域扩出来
 （待核 triply well-factorable 权 + $a$ 可变，见 A51）。
3. 数值：可继续 $T(N)$、$h1$（$N>8\cdot10^7$ 慢，单点 ~10 分钟）。

## 附：核验工程已抽出（14:44 北京）

`../grh2cbg-verification/`（工作区根目录）独立存放：
`VERIFY_GRH_IMPLIES_CBG.md`、`LIN_READ_2027-01-01.md`、`OVERLAP_2027-01-01.md`、
`lin_roughparity_extracted.txt`、`README.md`（含链接与待办）。
原始 PDF 在 `../references/GRH2CBG/`（6 份，用户下载）。

结论：GRH(Lean 已验) + Lin Thm 1.2(纸) + 部分求和 + Huang–Li(纸) ⟹ CBG；
Lin 内部未见断裂；外部引用（Lichtman 3 篇）未逐条对原文。
