# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-04

### Added
- 初始版本发布
- 自动读取音频文件的ID3标签信息
- 按"歌手/专辑/歌曲"结构自动整理文件
- 支持多种音频格式(MP3, FLAC, M4A, OGG, WAV)
- Dry-run预览模式
- 复制模式(--copy)
- 递归扫描子文件夹(--recursive)
- 美观的进度条和统计报告(使用Rich库)
- 智能处理缺失标签(skip/unknown/filename三种策略)
- 自动处理重复文件名
- 清理文件名中的非法字符
