# http://min.com/1
# http://max.com/{gen}
import random
import string

import pytest

from main import url_shortener, DEFAULT_NDIGIT, HOST, get_original_url, DB_LEN_MAX

random.seed(1)
DEFAULT_LEN = len(HOST) + DEFAULT_NDIGIT

@pytest.fixture
def db_clear():
    DB.

def generate_short_url(ndigits: int) -> str:
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=ndigits))


OR_URL = "https://revolut.com/some-very/long/page/name"


@pytest.mark.parametrize("original_url", [
    "https://min.com",
    "https://revolut.com/some-very/long/page/name",
    f"https://revolut.com/{generate_short_url(100)}"])
def test_simple_len(original_url):
    s_url = url_shortener(original_url)
    assert len(s_url) == DEFAULT_LEN
    assert HOST in s_url


def test_simple_positive():
    or_url = "https://revolut.com/some-very/long/page/name"
    s_url = url_shortener(or_url)
    assert len(s_url) == DEFAULT_LEN
    assert s_url.startswith("https://rev.me/")

    s_url_2 = get_original_url(or_url)
    assert s_url == s_url_2

def test_simple_negative():
    or_url = "https://revolut.com/some-very/long/page/name"
    _ = url_shortener(or_url)

    s_url_2 = get_original_url(or_url + "123123")
    assert s_url_2 is None

def test_capacity_restriction():
    for i in range(DB_LEN_MAX):
        or_url = OR_URL + str(i)
        _ = url_shortener(or_url)

    with pytest.raises(AssertionError):
        _ = url_shortener(OR_URL)
