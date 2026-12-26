# 🎵 Music Organizer

> Automatically organize messy music files by artist/album structure

[![Python Version](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

[English](#english) | [中文](#chinese)

---

<a name="english"></a>

## ✨ Features

- 🎯 **Automatic Organization** - Reads ID3 tags from audio files and automatically organizes them into "Artist/Album/Song.mp3" structure
- 🎨 **Beautiful Interface** - Provides colorful progress bars and statistics using Rich library
- 🔍 **Preview Mode** - Dry-run mode lets you preview the organization results first
- 📁 **Multi-format Support** - Supports MP3, FLAC, M4A, OGG, WAV and other formats
- 🛡️ **Safe & Reliable** - Intelligently handles duplicate files, missing tags, and special characters

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/PerryLink/music-organizer.git
cd music-organizer

# Install dependencies using Poetry
poetry install
```

### Basic Usage

```bash
# Organize music files in a directory
poetry run music-organizer ~/Downloads/Music

# Preview mode (doesn't actually move files)
poetry run music-organizer --dry-run ~/Downloads/Music

# Copy instead of move
poetry run music-organizer --copy ~/Downloads/Music ~/Music/Organized

# Recursively scan subfolders
poetry run music-organizer --recursive ~/Downloads/Music
```

## 📖 Usage Guide

### Command Line Options

```
music-organizer [OPTIONS] SOURCE_DIR [TARGET_DIR]

Arguments:
  SOURCE_DIR              Source folder path (required)
  TARGET_DIR              Target folder path (optional, defaults to organized/ under source folder)

Options:
  --dry-run              Preview mode, doesn't actually move files
  --copy                 Copy files instead of moving
  --recursive, -r        Recursively scan subfolders
  --extensions TEXT      File extensions (default: .mp3,.flac,.m4a,.ogg,.wav)
  --handle-missing TEXT  Strategy for handling missing tags (skip/unknown/filename)
  --version              Show version information
  --help                 Show help information
```

### Usage Examples

**Scenario 1: Organize downloaded music**

```bash
# Before: All MP3 files in one folder
~/Downloads/Music/
├── song1.mp3
├── song2.mp3
└── song3.mp3

# Run the organizer
poetry run music-organizer ~/Downloads/Music

# After: Automatically organized
~/Downloads/Music/organized/
├── Artist A/
│   └── Album X/
│       └── Track 01.mp3
├── Artist B/
│   └── Album Y/
│       └── Track 02.mp3
└── Artist C/
    └── Album Z/
        └── Track 03.mp3
```

**Scenario 2: Handle missing tags**

```bash
# Skip files with missing tags
poetry run music-organizer --handle-missing skip ~/Downloads/Music

# Put files with missing tags into "Unknown Artist/Unknown Album"
poetry run music-organizer --handle-missing unknown ~/Downloads/Music

# Extract information from filename (for "Artist - Title.mp3" format)
poetry run music-organizer --handle-missing filename ~/Downloads/Music
```

## 📁 Project Structure

```
music-organizer/
├── .github/
│   └── workflows/          # CI/CD configuration
│       ├── test.yml        # Automated testing
│       └── publish.yml     # PyPI publishing
├── src/
│   └── music_organizer/    # Source code
│       ├── __init__.py     # Version information
│       ├── __main__.py     # Entry point
│       ├── cli.py          # CLI interface
│       ├── core.py         # Core logic
│       └── utils.py        # Utility functions
├── tests/                  # Test code
│   ├── __init__.py
│   └── test_core.py
├── examples/               # Usage examples
│   └── example_usage.md
├── .gitignore
├── CHANGELOG.md            # Change log
├── CONTRIBUTING.md         # Contribution guide
├── LICENSE                 # Apache 2.0 License
├── pyproject.toml          # Poetry configuration
├── QUICKSTART.md           # Quick start guide
├── README.md               # Main documentation
└── TODO.md                 # TODO list
```

## 🛠️ Tech Stack

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| Core Library | mutagen | ^1.47.0 | Read audio file ID3 tags |
| CLI Framework | click | ^8.1.7 | Command line argument parsing |
| UI Enhancement | rich | ^13.7.0 | Progress bars and colored output |
| Testing | pytest | ^7.4.0 | Unit testing |
| Code Quality | black | ^23.12.0 | Code formatting |
| Linting | ruff | ^0.1.9 | Code linting |
| Package Manager | poetry | latest | Dependency management and packaging |

## 🧪 Development

### Running Tests

```bash
poetry run pytest -v
```

### Code Quality Check

```bash
# Format code
poetry run black src/

# Lint code
poetry run ruff check src/
```

## 📝 Documentation

- [Quick Start Guide](QUICKSTART.md)
- [Detailed Design Document](DESIGN.md)
- [Usage Examples](examples/example_usage.md)
- [Contribution Guide](CONTRIBUTING.md)

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📄 License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

Copyright 2026 PerryLink (novelnexusai@outlook.com)

## 🙏 Acknowledgments

Thanks to the following open source projects:
- [mutagen](https://github.com/quodlibet/mutagen) - Audio metadata processing
- [rich](https://github.com/Textualize/rich) - Terminal beautification
- [click](https://github.com/pallets/click) - CLI framework
- [poetry](https://python-poetry.org/) - Python package management

---

<a name="chinese"></a>

# 🎵 Music Organizer

> 自动整理杂乱的音乐文件，按歌手/专辑结构归档

[![Python 版本](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![代码风格: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

## ✨ 特性

- 🎯 **自动整理** - 读取音频文件的ID3标签，自动按"歌手/专辑/歌曲.mp3"结构归档
- 🎨 **美观界面** - 使用Rich库提供彩色进度条和统计报告
- 🔍 **预览模式** - Dry-run模式让你先预览整理结果
- 📁 **多格式支持** - 支持MP3、FLAC、M4A、OGG、WAV等格式
- 🛡️ **安全可靠** - 智能处理重复文件、缺失标签、特殊字符

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/PerryLink/music-organizer.git
cd music-organizer

# 使用Poetry安装依赖
poetry install
```

### 基本使用

```bash
# 整理目录中的音乐文件
poetry run music-organizer ~/Downloads/Music

# 预览模式（不实际移动文件）
poetry run music-organizer --dry-run ~/Downloads/Music

# 复制而不是移动
poetry run music-organizer --copy ~/Downloads/Music ~/Music/Organized

# 递归扫描子文件夹
poetry run music-organizer --recursive ~/Downloads/Music
```

## 📖 使用指南

### 命令行选项

```
music-organizer [选项] 源目录 [目标目录]

参数:
  源目录                  源文件夹路径（必需）
  目标目录                目标文件夹路径（可选，默认为源文件夹下的organized/）

选项:
  --dry-run              预览模式，不实际移动文件
  --copy                 复制文件而不是移动
  --recursive, -r        递归扫描子文件夹
  --extensions TEXT      文件扩展名（默认: .mp3,.flac,.m4a,.ogg,.wav）
  --handle-missing TEXT  处理缺失标签的策略（skip/unknown/filename）
  --version              显示版本信息
  --help                 显示帮助信息
```

### 使用示例

**场景1: 整理下载的音乐**

```bash
# 整理前：所有MP3文件堆在一个文件夹
~/Downloads/Music/
├── song1.mp3
├── song2.mp3
└── song3.mp3

# 运行整理工具
poetry run music-organizer ~/Downloads/Music

# 整理后：自动归档
~/Downloads/Music/organized/
├── 歌手A/
│   └── 专辑X/
│       └── 歌曲01.mp3
├── 歌手B/
│   └── 专辑Y/
│       └── 歌曲02.mp3
└── 歌手C/
    └── 专辑Z/
        └── 歌曲03.mp3
```

**场景2: 处理缺失标签**

```bash
# 跳过缺失标签的文件
poetry run music-organizer --handle-missing skip ~/Downloads/Music

# 将缺失标签的文件放入"Unknown Artist/Unknown Album"
poetry run music-organizer --handle-missing unknown ~/Downloads/Music

# 从文件名提取信息（适用于"歌手 - 歌曲.mp3"格式）
poetry run music-organizer --handle-missing filename ~/Downloads/Music
```

## 📁 项目结构

```
music-organizer/
├── .github/
│   └── workflows/          # CI/CD配置
│       ├── test.yml        # 自动化测试
│       └── publish.yml     # PyPI发布
├── src/
│   └── music_organizer/    # 源代码
│       ├── __init__.py     # 版本信息
│       ├── __main__.py     # 入口点
│       ├── cli.py          # CLI接口
│       ├── core.py         # 核心逻辑
│       └── utils.py        # 工具函数
├── tests/                  # 测试代码
│   ├── __init__.py
│   └── test_core.py
├── examples/               # 使用示例
│   └── example_usage.md
├── .gitignore
├── CHANGELOG.md            # 更新日志
├── CONTRIBUTING.md         # 贡献指南
├── LICENSE                 # Apache 2.0许可证
├── pyproject.toml          # Poetry配置
├── QUICKSTART.md           # 快速开始
├── README.md               # 主文档
└── TODO.md                 # 待办事项
```

## 🛠️ 技术栈

| 类别 | 技术 | 版本 | 用途 |
|------|------|------|------|
| 核心库 | mutagen | ^1.47.0 | 读取音频文件ID3标签 |
| CLI框架 | click | ^8.1.7 | 命令行参数解析 |
| 界面美化 | rich | ^13.7.0 | 进度条和彩色输出 |
| 测试框架 | pytest | ^7.4.0 | 单元测试 |
| 代码质量 | black | ^23.12.0 | 代码格式化 |
| 代码检查 | ruff | ^0.1.9 | 代码检查 |
| 包管理 | poetry | latest | 依赖管理和打包 |

## 🧪 开发

### 运行测试

```bash
poetry run pytest -v
```

### 代码质量检查

```bash
# 格式化代码
poetry run black src/

# 代码检查
poetry run ruff check src/
```

## 📝 文档

- [快速开始指南](QUICKSTART.md)
- [详细设计文档](DESIGN.md)
- [使用示例](examples/example_usage.md)
- [贡献指南](CONTRIBUTING.md)

## 🤝 贡献

欢迎贡献！详情请参阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 📄 许可证

本项目采用 Apache License 2.0 许可证 - 详见 [LICENSE](LICENSE) 文件。

版权所有 2026 PerryLink (novelnexusai@outlook.com)

## 🙏 致谢

感谢以下开源项目：
- [mutagen](https://github.com/quodlibet/mutagen) - 音频元数据处理
- [rich](https://github.com/Textualize/rich) - 终端美化
- [click](https://github.com/pallets/click) - CLI框架
- [poetry](https://python-poetry.org/) - Python包管理
