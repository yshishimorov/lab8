"""Тесты CLI-интерфейса."""

from lab8_ecosystem.cli import main


def test_cli_prints_calculation_result(capsys) -> None:
    exit_code = main(["add", "2", "3"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.strip() == "5.0"
