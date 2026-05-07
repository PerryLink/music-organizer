# 使用示例

## 基本使用

### 1. 整理当前目录的音乐文件

```bash
music-organizer ~/Downloads/Music
```

输出:
```
🎵 Music Organizer v1.0.0

📂 扫描目录: /Users/username/Downloads/Music
找到 50 个音频文件

整理文件中... ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 100% 50/50

✅ 完成!

项目      数值
────────────────
总文件数  50
已整理    48
已跳过    2
错误      0
总大小    256.3 MB

📁 输出目录: /Users/username/Downloads/Music/organized
```

### 2. 预览模式(不实际移动文件)

```bash
music-organizer --dry-run ~/Downloads/Music
```

输出:
```
🔍 预览模式 (不会实际移动文件)

  ✓ song1.mp3 → Taylor Swift/1989/Shake It Off.mp3
  ✓ song2.mp3 → Ed Sheeran/Divide/Shape of You.mp3
  ⚠ song3.mp3 → [跳过] 缺失标签
  ✓ song4.mp3 → Adele/25/Hello.mp3
```

### 3. 复制而不是移动

```bash
music-organizer --copy ~/Downloads/Music ~/Music/Organized
```

保留原文件,在目标目录创建副本。

### 4. 递归扫描子文件夹

```bash
music-organizer --recursive ~/Downloads/Music
```

扫描所有子文件夹中的音频文件。

## 高级用法

### 5. 自定义文件扩展名

```bash
music-organizer --extensions .mp3,.flac ~/Downloads/Music
```

只处理 MP3 和 FLAC 文件。

### 6. 处理缺失标签的策略

#### 跳过缺失标签的文件
```bash
music-organizer --handle-missing skip ~/Downloads/Music
```

#### 将缺失标签的文件放入"Unknown"文件夹
```bash
music-organizer --handle-missing unknown ~/Downloads/Music
```

输出结构:
```
organized/
├── Unknown Artist/
│   └── Unknown Album/
│       └── song_without_tags.mp3
└── Known Artist/
    └── Known Album/
        └── known_song.mp3
```

#### 从文件名提取信息
```bash
music-organizer --handle-missing filename ~/Downloads/Music
```

适用于文件名格式为 "Artist - Title.mp3" 的情况。

## 实际场景

### 场景 1: 整理从 YouTube 下载的音乐

```bash
# 下载的文件通常没有完整的标签
cd ~/Downloads/YouTube-Music

# 先预览
music-organizer --dry-run --handle-missing filename .

# 确认无误后执行
music-organizer --handle-missing filename .
```

### 场景 2: 备份音乐库

```bash
# 复制到外部硬盘,保持原文件不变
music-organizer --copy --recursive ~/Music /Volumes/Backup/Music
```

### 场景 3: 清理混乱的音乐文件夹

```bash
# 递归扫描所有子文件夹,整理到统一结构
music-organizer --recursive ~/Downloads/Music-Mess
```

整理前:
```
Music-Mess/
├── random_folder1/
│   ├── song1.mp3
│   └── song2.mp3
├── random_folder2/
│   └── song3.mp3
└── song4.mp3
```

整理后:
```
Music-Mess/organized/
├── Artist A/
│   └── Album X/
│       ├── Track 01.mp3
│       └── Track 02.mp3
└── Artist B/
    └── Album Y/
        └── Track 01.mp3
```

### 场景 4: 处理特殊字符

```bash
# 自动清理文件名中的非法字符
music-organizer ~/Downloads/Music
```

处理前:
```
Artist: Name/Album? Title/Song* Name.mp3
```

处理后:
```
Artist_ Name/Album_ Title/Song_ Name.mp3
```

## 组合使用

```bash
# 递归扫描 + 复制模式 + 从文件名提取信息
music-organizer --recursive --copy --handle-missing filename \
  ~/Downloads/Music ~/Music/Organized

# 预览 + 递归 + 只处理 MP3
music-organizer --dry-run --recursive --extensions .mp3 \
  ~/Downloads/Music
```

## 常见问题

### Q: 如何撤销整理操作?

A: 如果使用了移动模式(默认),文件已经被移动。建议先使用 `--dry-run` 预览,或使用 `--copy` 模式保留原文件。

### Q: 重复文件如何处理?

A: 自动在文件名后添加数字后缀,如 `song.mp3`, `song_1.mp3`, `song_2.mp3`。

### Q: 支持哪些音频格式?

A: 默认支持 MP3, FLAC, M4A, OGG, WAV。可以通过 `--extensions` 自定义。

### Q: 如何处理没有标签的文件?

A: 使用 `--handle-missing` 选项:
- `skip`: 跳过
- `unknown`: 放入 "Unknown Artist/Unknown Album"
- `filename`: 从文件名提取(适用于 "Artist - Title.mp3" 格式)
