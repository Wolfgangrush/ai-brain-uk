"""Tests for CLI `init` command optional directory argument."""

import sys

from aibrain_uk import cli


def test_cli_init_without_dir_defaults_to_cwd(monkeypatch):
    captured = {}
    monkeypatch.setattr(cli, "cmd_init", lambda args: captured.update(dir=args.dir))
    monkeypatch.setattr(sys, "argv", ["aibrain-uk", "init"])
    cli.main()
    assert captured["dir"] == "."


def test_cli_init_with_explicit_dir(monkeypatch):
    captured = {}
    monkeypatch.setattr(cli, "cmd_init", lambda args: captured.update(dir=args.dir))
    monkeypatch.setattr(sys, "argv", ["aibrain-uk", "init", "/tmp/sample-project"])
    cli.main()
    assert captured["dir"] == "/tmp/sample-project"
