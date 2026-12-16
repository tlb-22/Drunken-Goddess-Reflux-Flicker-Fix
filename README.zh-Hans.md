# Drunken Goddess Reflux Flicker Fix

<p align="center">
  <a href="README.md">English</a> ·
  <strong>简体中文</strong>
</p>

在 **VMware Fusion** 中运行[《酒鬼女神的酒诡》](https://store.steampowered.com/app/4150720/)时，选中酒杯后、等待碰杯期间，画面可能会反复闪黑。本补丁用于修复这一问题。

这是一个非官方补丁生成器，在浏览器中离线运行，不会改动游戏原文件或存档。

- **支持版本** — 仅支持 Steam Windows 版 Build 27263398。
- **实测环境** — 搭载 Apple 芯片的 Mac（macOS 27.2.1），通过 VMware Fusion 26.0.0 运行 Windows 11 ARM。

## 安装

1. 点击 **Code → Download ZIP** 下载本项目并解压。用 Edge 或 Chrome 打开 `index.html`，点击右上角的「简体中文」。
2. 退出游戏。在 Steam 库中右键游戏，选择「管理 → 浏览本地文件」，进入 `PUKEY_GODDESS_SHOT_TRICK\Content\Paks`。
3. 在网页中选择该目录下的 `PUKEY_GODDESS_SHOT_TRICK-Windows.ucas`，校验通过后点击「下载补丁 ZIP」。
4. 将补丁 ZIP 中的三个文件直接解压到 `Paks` 目录。若已有同名文件，请先备份。重新启动游戏即可。

如需卸载补丁或准备更新游戏，请先将以下三个文件移出 `Paks` 目录。

- `ZZ_WaitLayer_10_P.pak`
- `ZZ_WaitLayer_10_P.utoc`
- `ZZ_WaitLayer_10_P.ucas`

## 工作原理

等待碰杯的动画会交替读取纹理的第 0 层和第 1 层，但这张纹理只有第 0 层。在 VMware 中，读取第 1 层时可能返回黑色。补丁通过 `[0, 0]` 帧映射让两帧都使用第 0 层，保留原图和动画节奏。

生成器从玩家本地的游戏文件中读取所需数据。

<details>
<summary>编译解码器</summary>

`index.html` 内嵌了基于 [oozextract](https://github.com/lvlvllvlvllvlvl/oozextract) 的 WebAssembly 解码器。如需重新编译，请安装 Rust 和 `wasm32-unknown-unknown` 目标，在仓库根目录运行 `python3 decoder/rebuild.py`。普通玩家无需编译。

</details>
