from omarchy.cli.main import main


def test_help_runs() -> None:
  assert main(["--help"]) == 0


def test_commands_stub_runs(capsys) -> None:
  assert main(["commands"]) == 0
  assert "not implemented yet" in capsys.readouterr().out

