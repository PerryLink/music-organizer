"""命令行接口模块"""

from pathlib import Path
import click
from rich.console import Console

from . import __version__
from .core import MusicOrganizer


@click.command()
@click.argument(
    "source_dir", type=click.Path(exists=True, file_okay=False, path_type=Path)
)
@click.argument("target_dir", type=click.Path(path_type=Path), required=False)
@click.option("--dry-run", is_flag=True, help="预览模式,不实际移动文件")
@click.option("--copy", is_flag=True, help="复制文件而不是移动")
@click.option("--recursive", "-r", is_flag=True, help="递归扫描子文件夹")
@click.option("--extensions", default=".mp3,.flac,.m4a,.ogg,.wav", help="文件扩展名(逗号分隔)")
@click.option(
    "--handle-missing",
    type=click.Choice(["skip", "unknown", "filename"]),
    default="unknown",
    help="处理缺失标签的策略",
)
@click.version_option(version=__version__)
def main(source_dir, target_dir, dry_run, copy, recursive, extensions, handle_missing):
    """
    音乐文件自动整理工具

    按照"歌手/专辑/歌曲.mp3"的结构自动归档音乐文件

    示例:

        music-organizer ~/Downloads/Music

        music-organizer --dry-run ~/Downloads/Music

        music-organizer --copy ~/Downloads/Music ~/Music/Organized
    """
    console = Console()

    # 设置目标目录
    if target_dir is None:
        target_dir = source_dir / "organized"

    # 解析扩展名（统一小写并补齐前导点）
    ext_list = set()
    for ext in extensions.split(","):
        ext = ext.strip().lstrip(".").lower()
        if ext:
            ext_list.add(f".{ext}")

    # 配置选项
    options = {
        "dry_run": dry_run,
        "copy": copy,
        "recursive": recursive,
        "extensions": ext_list,
        "handle_missing": handle_missing,
    }

    try:
        organizer = MusicOrganizer(source_dir, target_dir, options)
        organizer.run()
    except KeyboardInterrupt:
        console.print("\n[yellow]操作已取消[/yellow]")
    except Exception as e:
        console.print(f"\n[red]错误: {e}[/red]")
        raise


if __name__ == "__main__":
    main()
