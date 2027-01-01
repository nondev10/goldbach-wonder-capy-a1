# CORRIGENDA_2027-01-01.md —— 15:20 的更正（照 `grh2cbg-verification/VERDICT_2027-01-01.md`）

1. **Huang–Li Thm 1.1 是有条件的**（arXiv:2005.03811v2）：需 $EH(N^\theta(\log N)^{2A+8})$ 与 $EH_\mu(N^{1-\theta})$
   （$0<\theta<1$）。所以「CBG ⟺ $F(N)=o(N)$」**也是在 $EH+EH_\mu$ 下**的等价，不是无条件等价。
2. 因此本仓库的条件链应写成
   $$(B)\ \text{（或 }(U)\text{、}(C)\text{）}\ +\ EH_\mu(\text{level}>1/2)\ \Longrightarrow\ \text{CBG},$$
   `CONDITIONAL.md` §7 定理 2、`MANUSCRIPT.md` §2 的「(HL) ⟹ CBG」都要补上这一条。
3. **「Dirichlet GRH ⟹ CBG」不成立**：Lin 的 Thm 1.2 只给 $F(N)=o(N)$，补不上 $EH_\mu$ level $>1/2$。
4. Lin 的 Lean 仓库（`farey-goldbach-grh`）证的是另一篇更弱的论文（AP 中例外集界），不能当 Thm 1.2 的证书。
5. 本文件不改 `CONDITIONAL.md` 的证明文本（那部分（B）⟹$F(N)=o(N)$ 的推导本身不受影响），只改引用 (HL) 的**条件性**。
