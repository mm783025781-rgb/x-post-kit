from xpostkit.cli import main


def test_count_cli(tmp_path, capsys):
    f = tmp_path / "p.txt"
    f.write_text("比特币 BTC", encoding="utf-8")
    assert main(["count", str(f)]) == 0
    assert capsys.readouterr().out.strip() == "10/280"
