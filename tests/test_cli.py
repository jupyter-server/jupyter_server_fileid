import importlib
import subprocess
import sys

import pytest

import jupyter_server_fileid


def test_cli_help():
    pytest.importorskip("click")
    from click.testing import CliRunner

    from jupyter_server_fileid import cli

    runner = CliRunner()
    result = runner.invoke(cli.main, ["--help"])
    assert result.exit_code == 0
    assert "drop" in result.output


def test_cli_missing_click_import_and_call(monkeypatch):
    monkeypatch.setitem(sys.modules, "click", None)
    prev_cli = sys.modules.pop("jupyter_server_fileid.cli", None)
    prev_attr = jupyter_server_fileid.__dict__.pop("cli", None)
    try:
        cli = importlib.import_module("jupyter_server_fileid.cli")
        with pytest.raises(SystemExit) as exc_info:
            cli.main()
    finally:
        if prev_cli is None:
            sys.modules.pop("jupyter_server_fileid.cli", None)
        else:
            sys.modules["jupyter_server_fileid.cli"] = prev_cli
        if prev_attr is None:
            jupyter_server_fileid.__dict__.pop("cli", None)
        else:
            jupyter_server_fileid.__dict__["cli"] = prev_attr

    message = str(exc_info.value)
    assert "jupyter_server_fileid[cli]" in message
    assert "click" in message


def test_cli_missing_click_error_message():
    script = (
        "import sys; sys.modules['click'] = None; "
        "from jupyter_server_fileid.cli import main; main()"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script],
        check=False,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "jupyter_server_fileid[cli]" in proc.stderr
    assert "click" in proc.stderr
    assert "Traceback" not in proc.stderr
