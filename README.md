# 🎬 OpenClaw Video Agent

一个基于 YOLO 的本地视频自动剪辑工具，用于从家庭监控视频中自动提取“有人活动”的片段，生成高价值短视频。

> 🚀 适用于：宝宝成长记录 / 家庭生活剪辑 / 安防视频筛选  
> 🧠 核心能力：人检测 + 自动剪辑 + 流水线处理

---

## ✨ 功能特性

- 📂 自动监听文件夹（支持 NAS / 本地目录）
- 🧠 基于 YOLOv8 的人体检测
- ✂️ 自动剪掉“无人片段”
- 🎞 生成多个短视频 clips
- ⚡ 本地运行，无需云服务
- 🔌 可扩展为 OpenClaw Workflow

---

## 🧱 项目结构

```
openclaw-video-agent/
├── main.py                # 主入口（监听目录）
├── detector.py            # YOLO人体检测
├── sampler.py             # 视频抽帧
├── segment.py             # 时间段生成
├── cutter.py              # FFmpeg剪辑
├── config.py              # 配置文件
├── requirements.txt
└── data/
    ├── input/             # 输入视频（可映射NAS）
    └── output/            # 输出剪辑视频
```

---

## ⚙️ 安装依赖

### 1️⃣ 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2️⃣ 安装 FFmpeg

Mac：

```bash
brew install ffmpeg
```

Linux：

```bash
sudo apt install ffmpeg
```

---

## 🚀 快速开始

### 1️⃣ 启动程序

```bash
python main.py
```

---

### 2️⃣ 放入视频

将视频文件放入：

```
data/input/
```

---

### 3️⃣ 自动处理

程序会自动：

```
检测视频 → 识别有人 → 生成片段 → 输出 clips
```

输出位置：

```
data/output/
```

---

## 🧠 工作原理

整体流程如下：

```
视频输入
   ↓
抽帧（每秒1帧）
   ↓
YOLO检测（person）
   ↓
时间段合并
   ↓
FFmpeg剪辑
   ↓
输出短视频
```

---

## ⚙️ 配置说明

在 `config.py` 中可调整：

```python
FRAME_INTERVAL = 1   # 每秒抽帧
MAX_GAP = 3          # 片段合并间隔（秒）
MIN_DURATION = 2     # 最小片段长度
```

---

## 📦 NAS 集成（推荐）

你可以将摄像头视频直接存入 NAS，然后映射到：

```
data/input/
```

实现自动化流程：

```
摄像头 → NAS → 本地监听 → 自动剪辑
```

---

## 🔌 OpenClaw 集成（进阶）

当前项目可以进一步拆分为 OpenClaw Skills：

- VideoSampler
- PersonDetector
- SegmentBuilder
- VideoCutter

并通过 Workflow 编排：

```yaml
trigger: file_created

steps:
  - sampler
  - detector
  - segment
  - cutter
```

---

## 🚀 Roadmap（产品方向）

- [ ] 宝宝识别（区分家庭成员）
- [ ] 情绪识别（笑 / 哭）
- [ ] 自动生成 vlog（加音乐 + 字幕）
- [ ] Web UI / 小程序展示
- [ ] 云端处理能力

---

## ⚠️ 注意事项

- YOLO 首次运行会自动下载模型
- 视频较大时处理时间较长
- 建议使用 SSD 提升性能

---

## 🤝 贡献

欢迎提 Issue / PR，一起把这个项目做成一个真正好用的家庭视频工具。

---

## 📄 License

MIT License

---

## 💡 项目背景

本项目最初用于：

> 自动整理宝宝成长视频，减少手动剪辑成本

目标是逐步演进为：

👉 一个「家庭 AI 视频助手」
