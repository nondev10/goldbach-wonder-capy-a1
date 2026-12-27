# 哥德巴赫猜想：方法全谱、真实前沿与形式化现状

> 本文是本项目（`v1/`）的文献与结构分析。**核心结论先行**：
>
> 1. 二元哥德巴赫猜想（CBG）在 2026 年 12 月**仍然是未解决的公开问题**。没有任何已知证明。
> 2. 因此本仓库**不含** CBG 的证明，也**不含**任何 `sorry`、`axiom` 或伪造的"定理"。任何声称"已证完"的产物要么依赖未证假设，要么依赖错误推理。
> 3. 本仓库交付的是：把**已知为真的东西**尽可能推到 Lean 内核可验证的极限，并把"缺口究竟在哪里"写成可复核的清单。见 `FRONTIER.md`。

---

## 1. 命题与逻辑关系

设 $p,q$ 表素数。

- **强（二元）形式** CBG：$\forall n\ge 4,\ 2\mid n \Rightarrow \exists p,q:\ p+q=n$。
- **弱（三元/奇数）形式** TBG：$\forall n\ge 7,\ 2\nmid n \Rightarrow \exists p,q,r:\ p+q+r=n$。

形式化事实（本仓库 `Goldbach/Basic.lean` 已机器验证）：

| 命题 | 方向 | 证明要点 |
| --- | --- | --- |
| CBG ⇒ TBG | 单向蕴含（不是等价） | 奇数 $n\ge7$ 时 $n-3$ 是 $\ge 4$ 的偶数，$n = 3+p+q$ |
| CBG ⇒ "每个 $n\ge 2$ 是 $\le 3$ 个素数之和" | 推论 | 偶数用 CBG，奇数用 $n-3$ |
| TBG ⇏ CBG | — | 三元分解对偶数不提供信息（$p+q+r$ 为偶数需三者同奇偶） |
| CBG ⟺ "每个 $m\ge2$ 满足 $2m$ 可分解" | 等价 | 换元 |
| CBG ⟺ "分解可取自较小素数 $\le n/2$" | 等价 | 排序 |

历史地位：**TBG 已被证明**——Vinogradov (1937) 证明"充分大的奇数"；Helfgott (2013) 补全所有奇数（$n\ge7$），并在 2026 年被 `calr3/ternary-goldbach` 在 Lean 4 中完整形式化（见 §7）。**CBG 没有对应的定理。**

记 $r(n) = \#\{(p,q): p+q=n\}$（Goldbach 分拆数，"Goldbach 彗星"）。Hardy–Littlewood 的**奇异级数**预测

$$r(n) \sim 2\Pi_2 \prod_{\substack{p\mid n\\ p>2}} \frac{p-1}{p-2}\cdot \frac{n}{\log^2 n},\qquad \Pi_2 = \prod_{p>2}\left(1-\frac{1}{(p-1)^2}\right)\approx 0.6602 .$$

这个渐近式是所有数值验证与启发式的出发点，但**至今只是猜想**（它是 Hardy–Littlewood 素数 $k$-tuple 猜想的推论）。

---

## 2. 圆法（Hardy–Littlewood / Vinogradov）——为什么三元成了、二元没成

设 $S(\alpha)=\sum_{p\le n} e(\alpha p)$（$e(x)=e^{2\pi i x}$），则

$$R(n)=\sum_{p+q=n}\log p\,\log q=\int_0^1 S(\alpha)^2 e(-\alpha n)\,d\alpha .$$

把 $[0,1]$ 分成**主弧** $\mathfrak M$（$\alpha$ 接近有理数 $a/q$，$q$ 小）与**次弧** $\mathfrak m$。

- **主弧**给出 $n\,\mathfrak S(n)/2$（$\mathfrak S$ 为奇异级数），这部分是初等的、可控的。
- **次弧**才是全部困难所在。三元情形需要 $\int_{\mathfrak m}|S|^3$ 的上界，而 $L^3$ 估计可以由 **Vinogradov 中值定理 / 双线性和（Vaughan 恒等式）** 得到，恰好够用 —— 这就是 Vaughan *The Hardy–Littlewood Method* 第 3.1 节 Theorem 3.3–3.4 的内容，其推论即"充分大奇数 = 三素数之和"。

二元情形只能处理**平均**：用 Bessel 不等式（Vaughan (3.20)）

$$\sum_{m\le n}|R_3(m)|^2 \le \int_{\mathfrak m}|S(\alpha)|^4 d\alpha ,$$

而 $\int|S|^4$ 对应**四元**问题，是可估的。于是得到的是 $L^2$（均方）结论，而不是逐点的渐近式：

> **Vaughan, Theorem 3.7 推论**：$E(n)$ 表示 $\le n$ 的不能写成两素数之和的偶数个数，则 $E(n)\ll n(\log n)^{-A}$（任意固定 $A$）。

即"**几乎所有**偶数都是两素数之和"（Estermann 1938 的经典结论的现代形式）。这正是本仓库中"逐点 vs 平均"这条分水岭的严格表述：

- **平均意义**（$E(n)=o(n)$，甚至 $O(n^{1-\delta})$，Montgomery–Vaughan 1975）：**已证**。
- **逐点意义**（每个 $n$）：**未证**。逐点需要对单个 $n$ 的 $\int_{\mathfrak m}|S|^2$ 有近乎平方根级别的抵消，这超出了所有现有方法的能力；它大致相当于要求对 $S(\alpha)$ 在次弧上有"$n^{o(1)}$ 级"的控制，而目前只能证明 $n$ 的幂次级别的平凡界。

**这正是二元与三元的本质差别**：二元问题只有 2 个变量，$L^2$ 次弧信息不足；要逐点就相当于要 $L^\infty$ 信息。这也是为什么所有"改进"都在（a）例外集指数 $\delta$、（b）短区间、而不是（c）逐点。

条件性结果：**在 Dirichlet $L$-函数的 GRH 下**，CBG 对所有充分大偶数成立（Hardy–Littlewood 1923 的思想；现代显式版本由 Zinoviev、以及 2026 年的 Lean 形式化给出：$N\ge 4\times10^{18}$ 时 $N=p+m$，$\Omega(m)\le 2$）。注意 GRH 本身未证，因此这不是 CBG 的证明，而是 "CBG ← GRH" 的条件定理。

> ⚠ **更正（2026-12-27）**：上句的"GRH ⇒ CBG"**不成立**（至少不是已知的）。见 `paper/NOTES.md` §6.19 与 `paper/STATE.md` §3：
> 在 GRH 下，本文的 $\Lambda=\mu*\ln$ 类求和路线只给 $|F(N)|\ll N(\ln N)^2$，**不如**无条件的 $0.74792N$。
> 目前真正的条件前沿是：(i) Huang–Li 的 $EH+EH_\mu$；(ii) GRH + Hypothesis S（Liu–Li 2026，投影法）；
> (iii) Quasi-RH（弱得多）经 Lü–Wang–Wu 2026 Remark 3（未证注记）⇒ CBG。见 `paper/LWW_AUDIT.md`。
> 上句里 "$N=p+m$, $\Omega(m)\le2$" 是 Chen 型（1+2）而非 CBG，请勿混读。

---

## 3. 筛法路线与 parity problem（1+9 … 1+2 … 为什么到不了 1+1）

筛法给出"$n$ 的两个加数各自只有很少素因子"的结论：

| 年份 | 作者 | 结果 |
| --- | --- | --- |
| 1920 | Brun | $9+9$（Brun 筛） |
| 1950s–60s | Selberg, Wang, Pan, … | $1+c$ 逐步下降到 $1+5$、$1+4$、$1+3$ |
| 1966/1973 | **Chen Jingrun** | $1+2$：充分大偶数 $=p+P_2$（$P_2$ 为素数或两素数之积） |
| 2000s | 改进 | $1+1.9$（Li–Liu），$1+1.8938$（Wu）等 |

**Parity problem（Selberg）**：线性筛"无法区分"一个数的素因子个数是奇数还是偶数。直言说，筛法能控制 $n-p$ 的素因子个数上界，但无法排除"$n-p$ 有 2 个素因子而永不为素数"这种情形——除非额外注入"分布"信息。Chen 的突破在于 **switching principle**：把"$p+$ 素数"失败的情形转化为一个可筛的、更小的加权问题，代价是把结论削弱为 $P_2$。任何试图用纯筛法证 $1+1$ 的方案，都必须先打破 parity barrier，而这在 50 余年中无人做到。

---

## 4. 例外集与短区间（这一路的精确前沿）

设 $E(X)$ 为 $\le X$ 的非 Goldbach 偶数个数（"例外集"）。历史链条（均为**无条件**、但常数多为 ineffective）：

| 年份 | 作者 | 结果 |
| --- | --- | --- |
| 1937/38 | van der Corput；Čudakov；Estermann | $E(X) \ll_A X(\log X)^{-A}$（"几乎所有偶数"） |
| 1972 | Vaughan | $E(X) \ll X\exp(-c\sqrt{\log X})$ |
| 1975 | Montgomery–Vaughan | $E(X) \ll X^{1-\delta}$，某个（可计算但极小）$\delta>0$ |
| 1980 | Chen–Pan | $\delta > 0.01$ |
| 1989 | Chen–Liu | $\delta = 0.05$ |
| 1999/2000 | H. Li | $\delta = 0.079$；$E(X) < X^{0.914}$ |
| 2010 | W. C. Lu | $E(X) < X^{0.879}$ |
| 2010s– | Pintz | $\delta = 0.28$，即 $E(X) < X^{0.72}$ |
| 2026 | arXiv:2610.15559 | $E(X) \ll X^{7/12}$（$≈ X^{0.583}$），并有条件性改进 |

要点：
- **指数在降、但永远差着 $X$ 的一个正幂**，而且常数多是 ineffective（"存在 $X_0$"）。把"除例外"收紧到"无例外"，历史上从未做到过。
- 短区间：Linnik 型定理（"几乎所有 $x$ 附近的短区间内有 Goldbach 表示"）经 Kaczorowski–Perelli、Languasco–Perelli、Matomäki–Shao、Teräväinen 等推进，可到 $X^{\theta}$、$\theta$ 接近 $\sim 0.7$ 量级（条件于 GRH 更好），同样**不含最后一个例外**。

## 5. 其他被尝试的跨领域路线（诚实评估）

1. **L-函数 / 零点分布**：只提供"素数在等差数列中的分布"输入。它足以支持 GRH 条件下的 CBG，但 GRH 本身不可及；而无条件的最好分布结果（Bombieri–Vinogradov 级别）恰好卡在 $\sqrt{x}$ 的 level of distribution，「$1+1$ 需要 level $>1/2$」是同一堵墙的两面。
2. **谱理论 / Kloosterman 和**（Deshouillers–Iwaniec 谱大筛法）：改进了 $\int|S|^4$ 型估计，仍只作用于平均结果。
3. **模形式与模符号**（references 中 Stein 的 *Modular Forms: A Computational Approach*、*Modular Symbols* 两篇）：**与 CBG 无直接联系**。它们服务于 BSD、椭圆曲线、Hecke 特征值计算。把模形式硬套 CBG（例如把 $\sum_{p+q=n}$ 写成某个模形式的 Fourier 系数）需要先有一个"Goldbach 生成函数是模形式"的定理，而这等价于 CBG 本身（目前无人构造出这样的形式）。列为"范围外"更诚实。
4. **概率 / 随机模型**：给出 $r(n)\approx \mathfrak S(n)n/\log^2 n$ 的启发式与"零例外"预期，但概率论证不构成证明（且 Cramér 模型已被证明与素数真实分布有系统性偏差）。
5. **计算验证**：见 §6。它是**证伪工具**与**条件定理的输入**，不是证明。

---

## 6. 计算验证：现状与极限

| 年份 | 上界 | 团队 | 备注 |
| --- | --- | --- | --- |
| 1940 | $10^5$ | Pipping | 手算 |
| 1964–65 | $3.3\times10^7$ / $10^8$ | Shen；Stein & Stein | |
| 1998 | $10^{14}$ | Deshouillers, te Riele, Saouter | 同时给出"奇数 Goldbach 到 $10^{20}$" |
| 2012–14 | $\mathbf{4\times10^{18}}$ | **Oliveira e Silva, Herzog, Pardi** | 781.8 CPU-year；双检到 $4\times10^{17}$；最小加数 $\le 9781$ |

配套结果：Ramaré–Saouter 的"若偶数到 $N$ 都成立，则奇数 Goldbach 到约 $8.37\times10^{26}$ 成立"——这是 Helfgott 证明 TBG 时使用的有限验证输入。

**方法论要点**（也是本仓库采用的模式）：验证无穷多情形**不可能**靠计算完成；但"$[4,N]$ 已被验证"是一个可以被当作**假设**（hypothesis）注入形式化定理的合法输入。2026 年所有 Lean 形式化的 CBG 相关工作都采用这一模式（`SmallEvenPremise` / `BinaryGoldbachInput`）。

本仓库的贡献是在这个阶梯上补一格：**内核验证**（不依赖外部证书、不依赖编译器）能推到多大，并且这一步是用 Lean 自己的内核算出来的（见 `FRONTIER.md`）。

---

## 7. 形式化现状（2026-12 检索）

| 项目 | 内容 | 依赖 | 备注 |
| --- | --- | --- | --- |
| `calr3/ternary-goldbach` | Helfgott 三素数定理**完整**形式化 | Lean 4.33 + Mathlib | 无 `sorry`；主轴只用标准三公理；接受 2 个数值假设（Platt GRH、binary Goldbach 到 $4\times10^{18}$） |
| `subfish-zhou/goldbach-lean` | Chen $1+2$、Li–Liu $1+1.9$、Wu $1+1.8938$ | Lean 4.36 + Mathlib | "充分大"型，带显式下界 |
| `hakmesyo/goldbach-grh-explicit-lean` | GRH ⇒ $N=p+m$，$\Omega(m)\le2$，$N\ge4\times10^{18}$ | Lean 4.36 + Mathlib | 内核验证素数表（近 $10^7$ 个素数），不用 `native_decide` |
| `sthubbar/goldbach-lean` | 通向 CBG 的库 + 独立审计 | Mathlib | 明确声明"不声称证明猜想" |
| `alpha-squared-labs/Lean-Goldbach`、`qubyyang/AI4Math` | GRH 条件下的界、170 条已验证定理集合 | Mathlib | |

**本仓库（v1）的定位**：零依赖、自足的"内核计算 + 初等归约"路线，与上表**无任何代码重叠**（见 `ROUTE.md`）。这不是重复劳动：上表全部假设 Mathlib 与解析数论机器，目标是把 Helfgott/Chen 搬进 Lean；本仓库的目标是回答"**不借任何解析机器，内核自己能确认到多远，以及初等层面能推出什么**"。

---

## 8. 结构性障碍清单（为什么"穷尽一切手段"仍然不够）

1. **Parity barrier**：筛法全体（线性筛、Selberg $\Lambda^2$、Brun、larger sieve）在结构上无法检测"素因子个数奇偶"。CBG 需要 $\Omega(n-p)=1$ 的精确判定。
2. **逐点 vs 平均**：圆法只能给 $L^2$ 平均信息。要逐点，需要次弧上的平方根抵消，强度超出 Bombieri–Vinogradov 的 level-of-distribution 障碍。
3. **变量数不足**：加性组合的"少变量"困难。三元有三个变量的自由度，二元没有；这决定了 Vinogradov 中值定理可用而不可用于二元。
4. **缺乏代数结构**：与 FLT（有模形式/伽罗瓦表示的"刚性"结构）不同，CBG 的加性结构没有可攻击的代数不变量；一切已知结构（除 $\mathbb Z/2$ 的奇偶）都是"统计性"的。
5. **无"最后一个例外"的排除机制**：所有"除 $O(X^{1-\delta})$ 个例外"型定理都无法收紧到零例外，历史上每收一步都需要全新思想（Chen 的 switching、Helfgott 的显式圆法）。

**要真正解决，需要（研究纲领）**：要么（A）找到能把 $L^2$ 次弧估计升级为逐点估计的新机制；要么（B）打破 parity barrier（哪怕只在"$n-p$ 为素数 vs $P_2$"这一特例上）；要么（C）建立一个新的、把加性约束转成代数/几何约束的结构定理。三者目前都没有可行路径。

---

## 9. 参考文献

- R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge Tracts 125（本书 `references/THLM/`，§1.3 Goldbach's problem，§3.1 三元，§3.2 二元，Theorem 3.3–3.7）
- H. A. Helfgott, *The ternary Goldbach problem*, arXiv:1501.05438
- J. R. Chen, *On the representation of a large even integer as the sum of a prime and the product of at most two primes*, Sci. Sinica 16 (1973)
- T. Oliveira e Silva, S. Herzog, S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to $4\cdot10^{18}$*, Math. Comp. 83 (2014) 2033–2060
- O. Ramaré, R. Saouter, *Short effective intervals containing primes*, J. Number Theory 98 (2003)
- H. L. Montgomery, R. C. Vaughan, *The exceptional set in Goldbach's problem*, Acta Arith. 27 (1975)
- D. R. Heath-Brown, J.-C. Schlage-Puchta, *Linear equations in primes*, Mathematika (2002)
- W. A. Stein, *Modular Forms: A Computational Approach*（`references/stein-modform.pdf`）— 与本问题**无直接联系**，见 §5.3
- Lean 形式化：`calr3/ternary-goldbach`、`subfish-zhou/goldbach-lean`、`hakmesyo/goldbach-grh-explicit-lean`、`sthubbar/goldbach-lean`（2026）
