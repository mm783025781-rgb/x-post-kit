from xpostkit import fits, weighted_length


def test_ascii():
    assert weighted_length("hello") == 5


def test_cjk_counts_double():
    assert weighted_length("比特币") == 6


def test_mixed():
    assert weighted_length("BTC 跌了") == 4 + 4


def test_url_is_23():
    assert weighted_length("see https://example.com/a/very/long/path?x=1") == 4 + 23


def test_emoji_is_2():
    assert weighted_length("🚀") == 2
    assert weighted_length("👍🏽") == 2
    assert weighted_length("👨‍👩‍👧") == 2


def test_flag_is_2():
    assert weighted_length("🇺🇸") == 2


def test_blank_lines_count():
    assert weighted_length("a\n\nb") == 4


def test_limit():
    assert fits("a" * 280)
    assert not fits("a" * 281)
    assert not fits("中" * 141)
