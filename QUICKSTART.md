# 快速开始指南

## 安装

### 方式1: 使用 Poetry (推荐)

```bash
# 克隆项目
cd ./

# 安装依赖
poetry install

# 运行
poetry run music-organizer --help
```

### 方式2: 使用 pip

```bash
# 从源码安装
cd ./
pip install -e .

# 运行
music-organizer --help
```

## 第一次使用

### 1. 准备测试数据

创建一个测试文件夹,放入一些MP3文件:

```bash
mkdir ~/test-music
# 复制一些MP3文件到 ~/test-music
```

### 2. 预览模式(推荐先试试)

```bash
# 预览整理结果,不实际移动文件
poetry run music-organizer --dry-run ~/test-music
```

你会看到类似这样的输出:

```
🎵 Music Organizer v1.0.0

📂 扫描目录: /Users/you/test-music
找到 10 个音频文件

🔍 预览模式 (不会实际移动文件)

  ✓ song1.mp3 → Taylor Swift/1989/Shake It Off.mp3
  ✓ song2.mp3 → Ed Sheeran/Divide/Shape of You.mp3
  ⚠ song3.mp3 → [跳过] 缺失标签
```

### 3. 正式整理

确认预览结果无误后,执行实际整理:

```bash
# 移动文件到 organized/ 文件夹
poetry run music-organizer ~/test-music

# 或者复制而不是移动(保留原文件)
poetry run music-organizer --copy ~/test-music
```

### 4. 查看结果

```bash
# 查看整理后的目录结构
ls -R ~/test-music/organized
```

你会看到:

```
organized/
├── Artist A/
│   └── Album X/
│       ├── Track 01.mp3
│       └── Track 02.mp3
├── Artist B/
│   └── Album Y/
│       └── Track 03.mp3
└── Unknown Artist/
    └── Unknown Album/
        └── no_tags.mp3
```

## 常用命令

```bash
# 预览模式
poetry run music-organizer --dry-run ~/Music

# 复制模式(保留原文件)
poetry run music-organizer --copy ~/Music

# 递归扫描子文件夹
poetry run music-organizer --recursive ~/Music

# 处理缺失标签的文件
poetry run music-organizer --handle-missing filename ~/Music

# 只处理特定格式
poetry run music-organizer --extensions .mp3,.flac ~/Music

# 组合使用
poetry run music-organizer --dry-run --recursive --handle-missing filename ~/Music
```

## 开发模式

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

### 本地安装

```bash
# 以可编辑模式安装
poetry install

# 现在可以直接使用命令
music-organizer --help
```

## 故障排除

### 问题1: 找不到 mutagen 模块

```bash
# 重新安装依赖
poetry install
```

### 问题2: 权限错误

```bash
# 确保有读写权限
chmod -R u+rw ~/test-music
```

### 问题3: 文件名包含特殊字符

工具会自动清理特殊字符,将 `< > : " / \ | ? *` 替换为下划线。

### 问题4: 没有ID3标签的文件

使用 `--handle-missing` 选项:

```bash
# 跳过没有标签的文件
poetry run music-organizer --handle-missing skip ~/Music

# 放入 Unknown Artist/Unknown Album
poetry run music-organizer --handle-missing unknown ~/Music

# 从文件名提取信息(适用于 "Artist - Title.mp3" 格式)
poetry run music-organizer --handle-missing filename ~/Music
```

## 下一步

- 查看 [README.md](README.md) 了解完整功能
- 查看 [examples/example_usage.md](examples/example_usage.md) 了解更多使用场景
- 查看 [DESIGN.md](DESIGN.md) 了解项目设计

## 需要帮助?

- 查看帮助: `poetry run music-organizer --help`
- 提交问题: https://github.com/PerryLink/music-organizer/issues
