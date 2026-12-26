"""核心业务逻辑模块"""

from pathlib import Path
from typing import List
import shutil
from mutagen import File as MutagenFile
from rich.console import Console
from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
    TaskProgressColumn,
)
from rich.table import Table

from .utils import sanitize_filename, parse_filename, format_size


class MusicOrganizer:
    """音乐文件整理器"""

    SUPPORTED_EXTENSIONS = {".mp3", ".flac", ".m4a", ".ogg", ".wav"}

    def __init__(self, source_dir: Path, target_dir: Path, options: dict):
        self.source_dir = Path(source_dir)
        self.target_dir = Path(target_dir)
        self.options = options
        self.console = Console()

        self.stats = {
            "total": 0,
            "organized": 0,
            "skipped": 0,
            "errors": 0,
            "total_size": 0,
        }

    def scan_files(self) -> List[Path]:
        """扫描音频文件"""
        files = []
        extensions = set(self.options.get("extensions", self.SUPPORTED_EXTENSIONS))

        if self.options.get("recursive"):
            pattern = "**/*"
        else:
            pattern = "*"

        # 目标目录位于源目录内时，避免把已整理的输出再次作为输入
        source_root = self.source_dir.resolve()
        target_root = self.target_dir.resolve()
        skip_target = target_root != source_root and source_root in target_root.parents

        for file_path in self.source_dir.glob(pattern):
            if skip_target and target_root in file_path.resolve().parents:
                continue
            if file_path.is_file() and file_path.suffix.lower() in extensions:
                files.append(file_path)

        return files

    def extract_metadata(self, file_path: Path) -> dict:
        """提取ID3标签信息"""
        try:
            audio = MutagenFile(file_path)
            if audio is None:
                return None

            metadata = {"artist": None, "album": None, "title": None}

            # 尝试不同的标签格式
            if hasattr(audio, "tags") and audio.tags:
                tags = audio.tags

                # MP3
                if "TPE1" in tags:
                    metadata["artist"] = str(tags["TPE1"])
                elif "artist" in tags:
                    metadata["artist"] = (
                        str(tags["artist"][0])
                        if isinstance(tags["artist"], list)
                        else str(tags["artist"])
                    )

                if "TALB" in tags:
                    metadata["album"] = str(tags["TALB"])
                elif "album" in tags:
                    metadata["album"] = (
                        str(tags["album"][0])
                        if isinstance(tags["album"], list)
                        else str(tags["album"])
                    )

                if "TIT2" in tags:
                    metadata["title"] = str(tags["TIT2"])
                elif "title" in tags:
                    metadata["title"] = (
                        str(tags["title"][0])
                        if isinstance(tags["title"], list)
                        else str(tags["title"])
                    )

            return metadata

        except Exception as e:
            self.console.print(f"[yellow]警告: 无法读取 {file_path.name}: {e}[/yellow]")
            return None

    def generate_target_path(self, file_path: Path, metadata: dict) -> Path:
        """生成目标路径"""
        handle_missing = self.options.get("handle_missing", "unknown")

        # 处理缺失标签
        if not metadata or not all(
            [metadata.get("artist"), metadata.get("album"), metadata.get("title")]
        ):
            if handle_missing == "skip":
                return None
            elif handle_missing == "filename":
                metadata = parse_filename(file_path.name)
            else:  # unknown
                metadata = {
                    "artist": metadata.get("artist") or "Unknown Artist",
                    "album": metadata.get("album") or "Unknown Album",
                    "title": metadata.get("title") or file_path.stem,
                }

        # 清理文件名
        artist = sanitize_filename(metadata["artist"])
        album = sanitize_filename(metadata["album"])
        title = sanitize_filename(metadata["title"])

        # 生成路径
        target_path = self.target_dir / artist / album / f"{title}{file_path.suffix}"

        # 处理重复文件
        if target_path.exists():
            counter = 1
            while target_path.exists():
                target_path = (
                    self.target_dir
                    / artist
                    / album
                    / f"{title}_{counter}{file_path.suffix}"
                )
                counter += 1

        return target_path

    def organize_file(self, source: Path, target: Path, dry_run: bool = False):
        """移动/复制文件"""
        if dry_run:
            return

        target.parent.mkdir(parents=True, exist_ok=True)

        if self.options.get("copy"):
            shutil.copy2(source, target)
        else:
            shutil.move(str(source), str(target))

    def run(self) -> dict:
        """执行整理流程"""
        self.console.print("\n[bold cyan]🎵 Music Organizer v1.0.0[/bold cyan]\n")

        # 扫描文件
        self.console.print(f"[cyan]📂 扫描目录:[/cyan] {self.source_dir}")
        files = self.scan_files()
        self.stats["total"] = len(files)

        if not files:
            self.console.print("[yellow]未找到音频文件[/yellow]")
            return self.stats

        self.console.print(f"[green]找到 {len(files)} 个音频文件[/green]\n")

        dry_run = self.options.get("dry_run", False)
        if dry_run:
            self.console.print("[yellow]🔍 预览模式 (不会实际移动文件)[/yellow]\n")

        # 处理文件
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TaskProgressColumn(),
            console=self.console,
        ) as progress:
            task = progress.add_task("[cyan]整理文件中...", total=len(files))

            for file_path in files:
                try:
                    metadata = self.extract_metadata(file_path)
                    target_path = self.generate_target_path(file_path, metadata)

                    if target_path is None:
                        self.stats["skipped"] += 1
                        if dry_run:
                            self.console.print(
                                f"[yellow]  ⚠ {file_path.name} → [跳过] 缺失标签[/yellow]"
                            )
                    else:
                        file_size = file_path.stat().st_size
                        self.organize_file(file_path, target_path, dry_run)
                        self.stats["organized"] += 1
                        self.stats["total_size"] += file_size

                        if dry_run:
                            rel_path = target_path.relative_to(self.target_dir)
                            self.console.print(
                                f"[green]  ✓ {file_path.name} → {rel_path}[/green]"
                            )

                except Exception as e:
                    self.stats["errors"] += 1
                    self.console.print(f"[red]  ✗ {file_path.name}: {e}[/red]")

                progress.update(task, advance=1)

        # 显示统计
        self._print_summary()

        return self.stats

    def _print_summary(self):
        """显示统计报告"""
        self.console.print("\n[bold green]✅ 完成![/bold green]\n")

        table = Table(show_header=False, box=None)
        table.add_column("项目", style="cyan")
        table.add_column("数值", style="green")

        table.add_row("总文件数", str(self.stats["total"]))
        table.add_row("已整理", str(self.stats["organized"]))
        table.add_row("已跳过", str(self.stats["skipped"]))
        table.add_row("错误", str(self.stats["errors"]))
        table.add_row("总大小", format_size(self.stats["total_size"]))

        self.console.print(table)

        if not self.options.get("dry_run"):
            self.console.print(f"\n[cyan]📁 输出目录:[/cyan] {self.target_dir}")
