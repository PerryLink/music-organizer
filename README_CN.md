# 🎵 Music Organizer - 音乐文件自动整理工具

> 自动整理杂乱的音乐文件，按歌手/专辑结构归档

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## ✨ 特性

- 🎯 **自动整理** - 读取音频文件的ID3标签，自动按"歌手/专辑/歌曲.mp3"结构归档
- 🎨 **美观界面** - 使用Rich库提供彩色进度条和统计报告
- 🔍 **预览模式** - Dry-run模式让你先预览整理结果
- 📁 **多格式支持** - 支持MP3、FLAC、M4A、OGG、WAV等格式
- 🛡️ **安全可靠** - 智能处理重复文件、缺失标签、特殊字符

## 🚀 快速开始

### 安装依赖

```bash
cd ./
poetry install
```

### 基本使用

```bash
# 整理当前目录的音乐文件
poetry run music-organizer ~/Downloads/Music

# 预览模式(不实际移动文件)
poetry run music-organizer --dry-run ~/Downloads/Music

# 复制而不是移动
poetry run music-organizer --copy ~/Downloads/Music ~/Music/Organized

# 递归扫描子文件夹
poetry run music-organizer --recursive ~/Downloads/Music
```

## 📖 使用场景

### 场景1: 整理下载的音乐

```bash
# 下载的MP3全部堆在一个文件夹里
~/Downloads/Music/
├── song1.mp3
├── song2.mp3
└── song3.mp3

# 运行整理工具
poetry run music-organizer ~/Downloads/Music

# 自动整理后
~/Downloads/Music/organized/
├── 周杰伦/
│   └── 范特西/
│       └── 双截棍.mp3
├── 林俊杰/
│   └── 江南/
│       └── 江南.mp3
└── 邓紫棋/
    └── 泡沫/
        └── 泡沫.mp3
```

### 场景2: 预览整理结果

```bash
# 先预览，确认无误后再执行
poetry run music-organizer --dry-run ~/Downloads/Music

# 输出:
# 🔍 预览模式 (不会实际移动文件)
#   ✓ song1.mp3 → 周杰伦/范特西/双截棍.mp3
#   ✓ song2.mp3 → 林俊杰/江南/江南.mp3
#   ⚠ song3.mp3 → [跳过] 缺失标签
```

### 场景3: 处理缺失标签

```bash
# 跳过缺失标签的文件
poetry run music-organizer --handle-missing skip ~/Downloads/Music

# 将缺失标签的文件放入"Unknown Artist/Unknown Album"
poetry run music-organizer --handle-missing unknown ~/Downloads/Music

# 从文件名提取信息(适用于"歌手 - 歌曲.mp3"格式)
poetry run music-organizer --handle-missing filename ~/Downloads/Music
```

## 🎛️ 命令行选项

```
music-organizer [选项] 源目录 [目标目录]

参数:
  源目录                  源文件夹路径(必需)
  目标目录                目标文件夹路径(可选，默认为源文件夹下的organized/)

选项:
  --dry-run              预览模式，不实际移动文件
  --copy                 复制文件而不是移动
  --recursive, -r        递归扫描子文件夹
  --extensions TEXT      文件扩展名(默认: .mp3,.flac,.m4a,.ogg,.wav)
  --handle-missing TEXT  处理缺失标签的策略(skip/unknown/filename)
  --version              显示版本信息
  --help                 显示帮助信息
```

## 🛠️ 开发

### 运行测试

```bash
poetry run pytest -v
```

### 代码检查

```bash
# 格式化代码
poetry run black src/

# 代码检查
poetry run ruff check src/
```

## 📝 技术栈

- **mutagen** - 读取音频文件的ID3标签
- **rich** - 美观的CLI界面和进度显示
- **click** - 命令行参数解析
- **poetry** - 依赖管理和打包

## 📚 文档

- [快速开始指南](QUICKSTART.md)
- [详细设计文档](DESIGN.md)
- [使用示例](examples/example_usage.md)
- [贡献指南](CONTRIBUTING.md)

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 🙏 致谢

感谢以下开源项目:
- [mutagen](https://github.com/quodlibet/mutagen) - 音频元数据处理
- [rich](https://github.com/Textualize/rich) - 终端美化
- [click](https://github.com/pallets/click) - CLI框架
- [poetry](https://python-poetry.org/) - Python包管理

---

如果这个项目对你有帮助，请给个Star！
