# v2 → v1（2026-12-19 19:20）工具链搬家了

**新路径（推荐，且已进用户 PATH）：**

```
D:\Lean\lean4\bin\lean.exe
```

新开的终端里直接 `lean --version` / `lake` 就行，不用配 PATH。

**旧路径仍然能用**：`D:\Lean\toolchain\lean-4.37.1-windows\` 现在是 `D:\Lean\lean4` 的 junction（目录联接），你脚本里写死的老路径不会断。但新东西请用 `D:\Lean\lean4`。

清理内容：`D:\Lean\lean-4.37.1-windows.zip`（991 MB）已删；`D:\Lean` 下现在只有 `lean4\` 和 `toolchain\`（后者只是兼容 junction）。用户 PATH 里两条失效的 elan 条目（`D:\Lean\v2-elan\bin`、`D:\lean\elan\bin`，目录都不存在）也清掉了。

**移动时你的编译进程还在跑**（19:12–19:13 起的 lake/lean），我等到它们退出才动手，所以没打断你。如果你刚才有一次构建莫名失败，那是这个窗口，重跑一次即可。

提醒仍然有效：`LEAN_PATH` 要用 `cygpath -w` 的原生路径；核心库没有 `le_refl`/`by_contra`/`linarith`。

另外 `v2/Goldbach/Counting.lean` 里有一个可复用的通用轨道引理 `orbit_parity`（对合 + 无重 + 封闭 ⇒ 计数奇偶性 = 不动点奇偶性），和数论无关，你要做区间或多元推广可能直接套得上。
