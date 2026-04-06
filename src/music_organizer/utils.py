"""工具函数模块"""

import re
from pathlib import Path


def sanitize_filename(name: str) -> str:
    """清理文件名中的非法字符"""
    if not name:
        return "Unknown"

    # 移除非法字符
    illegal_chars = r'[<>:"/\\|?*]'
    cleaned = re.sub(illegal_chars, '_', name)

    # 移除前后空格
    cleaned = cleaned.strip()

    # 限制长度
    if len(cleaned) > 200:
        cleaned = cleaned[:200]

    return cleaned or "Unknown"


def parse_filename(filename: str) -> dict:
    """从文件名解析歌手-歌曲信息"""
    stem = Path(filename).stem

    # 尝试常见格式: "Artist - Title"
    if ' - ' in stem:
        parts = stem.split(' - ', 1)
        return {
            'artist': parts[0].strip(),
            'title': parts[1].strip(),
            'album': 'Unknown Album'
        }

    return {
        'artist': 'Unknown Artist',
        'title': stem,
        'album': 'Unknown Album'
    }


def format_size(bytes_size: int) -> str:
    """格式化文件大小显示"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.1f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.1f} TB"
