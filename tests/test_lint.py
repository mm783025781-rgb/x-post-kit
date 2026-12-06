from xpostkit import lint


def codes(text):
    return {i.code for i in lint(text)}


def test_too_long():
    assert "too-long" in codes("x" * 300)


def test_gold_cashtag():
    assert "ambiguous-cashtag" in codes("Gold fell 2% today $GOLD")


def test_cashtag_spam():
    assert "cashtag-spam" in codes("Up 3% $AAPL $MSFT $NVDA")


def test_unsourced():
    assert "unsourced-claim" in codes("Nvidia reportedly halted 100% of shipments")
    assert "unsourced-claim" not in codes("Nikkei says Nvidia reportedly halted 100% of shipments")


def test_generic_cta():
    assert "generic-cta" in codes("BTC at $45,316.\n\nThoughts?")


def test_clean_post():
    text = "Bitcoin closed at $45,316, 13.3% under its $52,250 realized price.\n\nBottom here, or 22% next?\n\n$BTC"
    assert not [i for i in lint(text) if i.level != "info"]
