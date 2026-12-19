# 工具链安装记录（本机 DESKTOP-M1E9BR9）

原则：**全部装在 D 盘 / 工作区之外的工具目录**，不用 Winget（不能指定目录）。

## 1. Lean 4 toolchain

| 项 | 值 |
| --- | --- |
| elan 版本 | 4.5.0 (`36ddaff58`, 2026-11-30) |
| `ELAN_HOME` | `D:\lean\elan` |
| toolchain | `leanprover/lean4:v4.38.0-rc1`（与 mathlib master 的 `lean-toolchain` 一致；本项目零依赖，也可换 4.37.1） |
| 安装方式 | 手工下载 release zip → 解压到 `D:\lean\elan\toolchains\leanprover--lean4---v4.38.0-rc1`，再用 elan 管理 |

使用的命令（记录以便复现）：

```bash
# elan
curl -L -o elan.zip https://gh-proxy.com/https://github.com/leanprover/elan/releases/latest/download/elan-x86_64-pc-windows-msvc.zip
python -c "import zipfile;zipfile.ZipFile('elan.zip').extractall('.')"
ELAN_HOME='D:\lean\elan' ./elan-init.exe -y --default-toolchain none

# toolchain (1.03 GB)
curl -L -o lean-windows.zip https://gh-proxy.com/https://github.com/leanprover/lean4/releases/download/v4.38.0-rc1/lean-4.38.0-rc1-windows.zip
python -c "import zipfile;zipfile.ZipFile('lean-windows.zip').extractall(r'D:\lean\elan\toolchains\leanprover--lean4---v4.38.0-rc1')"
```

坑：
- `7z x` 在这个机器上解这两个 zip 会报 "Cannot open the file as archive"，**改用 Python `zipfile` 正常**。
- GitHub 直连 4 KB/s；`gh-proxy.com` 单线程 39 KB/s、aria2 8–16 线程约 250 KB/s。
- **不要同时跑多个 aria2 实例写同一个输出文件**：会互相踩、速度掉到 25 KB/s（本机曾出现 6 个残留进程）。
- 邻居 v2 也在 `D:\lean\` 下工作，但各自用子目录（`v2-dl/`、`v2-elan/`、`v2-toolchain/`）；我这边用 `D:\lean\elan`、`D:\lean\lean-windows.zip`，互不重叠。

## 2. C 编译器（用于独立验证器，非 Lean 依赖）

| 项 | 值 |
| --- | --- |
| 工具 | mingw-w64 gcc 16.2.0（Scoop 已装，未在 PATH） |
| 路径 | `D:\Scoop\apps\mingw-winlibs\16.2.0-14.0.0-r1\mingw64\bin` |

```bash
export PATH="/d/Scoop/apps/mingw-winlibs/16.2.0-14.0.0-r1/mingw64/bin:$PATH"
gcc -O3 -march=native -o scripts/goldbach_verify.exe scripts/goldbach_verify.c -lm
```

## 3. 未安装 / 明确放弃

- **Mathlib**：不装。首次需 2–4 GB olean，按本机 250 KB/s 要数小时；本项目零依赖路线不需要它（见 `ROUTE.md`）。
- **Winget**：按要求不使用（无法指定安装目录）。
- Lean 的 `native_decide`：需要 C 编译器 + clang/link，本机未验证；本项目刻意不用。
