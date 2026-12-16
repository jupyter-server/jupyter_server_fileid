import sqlite3
import sys
from typing import Any

from .manager import default_db_path

main: Any

try:
    import click
except ImportError:

    def _missing_click(*_args: Any, **_kwargs: Any) -> None:
        sys.exit(
            "The 'click' package is required to use the jupyter-fileid CLI. "
            'Please install it via `pip install "jupyter_server_fileid[cli]"` '
            "or `pip install click`."
        )

    main = _missing_click
else:

    @click.group(name="main")
    @click.version_option()
    def _main() -> None:
        """Jupyter File ID server extension CLI."""

    @_main.command("drop")
    def drop() -> None:
        """Drops the file ID table at the default path."""
        con = sqlite3.connect(default_db_path)
        con.execute("DROP TABLE Files;")
        con.commit()
        con.close()
        click.echo(f"Successfully dropped file ID table at path {default_db_path}")

    main = _main
