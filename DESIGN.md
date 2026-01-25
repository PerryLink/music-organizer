# Music Organizer - 项目设计文档

## 1. 项目概述

### 产品定位
- **项目代号**: Project-096
- **产品名称**: music-organizer
- **核心价值**: 自动整理杂乱的MP3文件,按歌手/专辑结构归档
- **目标用户**: Python开发者、CLI工具用户、音乐收藏爱好者

### 核心痛点
下载的MP3文件全部堆在一个文件夹里,找歌困难,需要手动整理费时费力。

## 2. 技术架构

### 核心依赖
- **mutagen**: 读取音频文件的ID3标签信息
- **rich**: 提供美观的CLI界面和进度显示
- **click**: 命令行参数解析
- **pathlib**: 文件路径操作

### 目录结构
```
music-organizer/
├── src/
│   └── music_organizer/
│       ├── __init__.py          # 版本信息
│       ├── __main__.py          # 入口点
│       ├── cli.py               # CLI命令定义
│       ├── core.py              # 核心业务逻辑
│       └── utils.py             # 工具函数
├── tests/
│   ├── __init__.py
│   └── test_core.py
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── Creative.txt
```

## 3. 核心功能设计

### 3.1 命令行接口 (cli.py)

**主命令**: `music-organizer`

**参数设计**:
```bash
music-organizer [OPTIONS] SOURCE_DIR [TARGET_DIR]

参数:
  SOURCE_DIR              源文件夹路径(必需)
  TARGET_DIR              目标文件夹路径(可选,默认为源文件夹下的organized/)

选项:
  --dry-run              预览模式,不实际移动文件
  --copy                 复制文件而不是移动
  --pattern TEXT         目录结构模板(默认: {artist}/{album}/{title})
  --recursive            递归扫描子文件夹
  --extensions TEXT      文件扩展名(默认: .mp3,.flac,.m4a)
  --handle-missing TEXT  处理缺失标签的策略(skip/unknown/filename)
  --version              显示版本信息
  --help                 显示帮助信息
```

### 3.2 核心逻辑 (core.py)

**主要类和函数**:

```python
class MusicOrganizer:
    """音乐文件整理器"""

    def __init__(self, source_dir, target_dir, options):
        """初始化"""

    def scan_files(self) -> List[Path]:
        """扫描音频文件"""

    def extract_metadata(self, file_path: Path) -> dict:
        """提取ID3标签信息"""

    def generate_target_path(self, metadata: dict) -> Path:
        """生成目标路径"""

    def organize_file(self, source: Path, target: Path):
        """移动/复制文件"""

    def run(self) -> dict:
        """执行整理流程"""
```

**处理流程**:
1. 扫描源目录,找到所有音频文件
2. 读取每个文件的ID3标签(歌手、专辑、歌曲名)
3. 根据标签生成目标路径: `{artist}/{album}/{title}.mp3`
4. 创建目标目录结构
5. 移动/复制文件到目标位置
6. 显示处理进度和统计信息

**异常处理策略**:
- 文件无法读取: 跳过并记录
- 标签缺失: 根据--handle-missing策略处理
  - `skip`: 跳过该文件
  - `unknown`: 放入"Unknown Artist/Unknown Album"
  - `filename`: 从文件名提取信息
- 目标文件已存在: 自动重命名(添加数字后缀)
- 权限错误: 友好提示并继续

### 3.3 工具函数 (utils.py)

```python
def sanitize_filename(name: str) -> str:
    """清理文件名中的非法字符"""

def parse_filename(filename: str) -> dict:
    """从文件名解析歌手-歌曲信息"""

def format_size(bytes: int) -> str:
    """格式化文件大小显示"""

def create_summary_report(stats: dict) -> str:
    """生成整理报告"""
```

## 4. 输出设计

### 4.1 运行时输出
使用rich库提供美观的进度显示:
```
🎵 Music Organizer v1.0.0

📂 Scanning: /path/to/music
Found 150 audio files

🔄 Organizing files...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 150/150

✅ Summary:
  • Processed: 150 files
  • Organized: 145 files
  • Skipped: 5 files (missing tags)
  • Total size: 1.2 GB
  • Time: 3.5s

📁 Output directory: /path/to/music/organized
```

### 4.2 Dry-run模式输出
```
🔍 Dry-run mode (no files will be moved)

Would organize:
  ✓ song1.mp3 → Artist A/Album X/Track 01.mp3
  ✓ song2.mp3 → Artist B/Album Y/Track 02.mp3
  ⚠ song3.mp3 → [SKIP] Missing artist tag
  ...
```

## 5. 配置文件设计 (pyproject.toml)

```toml
[tool.poetry]
name = "music-organizer"
version = "1.0.0"
description = "自动整理音乐文件的CLI工具"
authors = ["PerryLink"]
license = "MIT"
readme = "README.md"

[tool.poetry.dependencies]
python = "^3.8"
mutagen = "^1.47.0"
rich = "^13.7.0"
click = "^8.1.7"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
black = "^23.12.0"
ruff = "^0.1.9"

[tool.poetry.scripts]
music-organizer = "music_organizer.cli:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

## 6. 测试策略

### 测试用例
1. 正常流程: 完整标签的MP3文件
2. 缺失标签: 部分或全部标签缺失
3. 特殊字符: 文件名/标签包含特殊字符
4. 重复文件: 目标位置已存在同名文件
5. 权限问题: 无读写权限的目录
6. 空目录: 源目录无音频文件

## 7. 发布计划

### MVP功能清单
- [x] 基本的文件扫描和移动
- [x] ID3标签读取
- [x] 按歌手/专辑/歌曲结构组织
- [x] 进度显示和统计
- [x] Dry-run预览模式
- [x] 基本错误处理

### 后续版本功能
- [ ] 配置文件支持
- [ ] 自定义目录结构模板
- [ ] 批量重命名功能
- [ ] 标签编辑功能
- [ ] 重复文件检测
- [ ] 图形界面

## 8. README展示要点

### 核心展示
1. **视觉钩子**: 使用GIF展示整理前后对比
2. **快速开始**: 一行命令安装和使用
3. **使用场景**: 展示3-5个典型使用案例
4. **特性列表**: 突出核心功能

### 示例命令
```bash
# 基本使用
music-organizer ~/Downloads/Music

# 预览模式
music-organizer --dry-run ~/Downloads/Music

# 复制而不是移动
music-organizer --copy ~/Downloads/Music ~/Music/Organized

# 递归扫描子文件夹
music-organizer --recursive ~/Downloads/Music
```

## 9. 实现优先级

### Phase 1: 核心功能 (MVP)
1. 项目结构搭建
2. 基本的文件扫描
3. ID3标签读取
4. 文件移动逻辑
5. 简单的CLI界面

### Phase 2: 用户体验
1. Rich进度显示
2. Dry-run模式
3. 详细的统计报告
4. 错误处理优化

### Phase 3: 高级功能
1. 自定义模板
2. 多种音频格式支持
3. 缺失标签智能处理
4. 配置文件支持

## 10. 技术细节

### 文件名清理规则
- 移除非法字符: `< > : " / \ | ? *`
- 替换为下划线或删除
- 限制长度(Windows: 255字符)
- 处理前后空格

### 目录结构模板变量
- `{artist}`: 歌手名
- `{album}`: 专辑名
- `{title}`: 歌曲名
- `{year}`: 年份
- `{genre}`: 流派
- `{track}`: 音轨号

### 支持的音频格式
- MP3 (.mp3)
- FLAC (.flac)
- M4A (.m4a)
- OGG (.ogg)
- WAV (.wav)
