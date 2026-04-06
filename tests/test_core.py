"""核心功能测试"""

import pytest
from pathlib import Path
from music_organizer.utils import sanitize_filename, parse_filename, format_size


def test_sanitize_filename():
    """测试文件名清理"""
    assert sanitize_filename("Artist/Album") == "Artist_Album"
    assert sanitize_filename("Song: Title") == "Song_ Title"
    assert sanitize_filename("  Spaces  ") == "Spaces"
    assert sanitize_filename("") == "Unknown"


def test_parse_filename():
    """测试从文件名解析信息"""
    result = parse_filename("Artist - Title.mp3")
    assert result['artist'] == "Artist"
    assert result['title'] == "Title"
    assert result['album'] == "Unknown Album"

    result = parse_filename("NoSeparator.mp3")
    assert result['artist'] == "Unknown Artist"
    assert result['title'] == "NoSeparator"


def test_format_size():
    """测试文件大小格式化"""
    assert format_size(500) == "500.0 B"
    assert format_size(1024) == "1.0 KB"
    assert format_size(1024 * 1024) == "1.0 MB"
    assert format_size(1024 * 1024 * 1024) == "1.0 GB"
