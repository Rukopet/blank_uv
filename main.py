import random
import string

DB: dict[str, str] = {}
DB_LEN_MAX = 100
DEFAULT_NDIGIT = 8
HOST = "https://rev.me/"

def get_short_url_or_none(original_url: str) -> str | None:
    return DB.get(original_url)

def save_url(original_url, short_url) -> str:
    db_len = len(DB)
    assert db_len != DB_LEN_MAX
    DB[short_url] = original_url
    return original_url

def generate_short_uri(ndigits: int) -> str:
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=ndigits))

def url_shortener(original_url: str) -> str:
    short_url = HOST + generate_short_uri(DEFAULT_NDIGIT)
    save_url(original_url, short_url)
    return short_url

def get_original_url(short_url: str) -> str:
    or_url = get_short_url_or_none(short_url)
    return or_url
