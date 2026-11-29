import pandas as pd
import pytest

from src.preprocessing import clean_dataset, inspect_url, registered_domain
from tests.helpers import make_synthetic_raw


@pytest.mark.parametrize("url,ok", [
    ("https://www.example.com/a", True), ("example.com/path?x=1", True),
    ("http://1.2.3.4/x", True), ("", False), ("a b.com", False),
    ("example.com/r?u=http://evil.com", False), ("mailto://x", False),
    ("http:///nohost", False), (None, False),
])
def test_inspect_url(url, ok):
    assert inspect_url(url)[0] is ok


def test_label_inversion_and_cleaning():
    raw = pd.DataFrame({"url": ["https://a.com", "http://b.com", "http://b.com", "http://c.com", "http://c.com", ""],
                        "label": [1, 0, 0, 1, 0, 1]})
    out = clean_dataset(raw).set_index("url")["label"]
    assert out["https://a.com"] == 0      # gốc 1 = hợp lệ -> 0
    assert out["http://b.com"] == 1       # gốc 0 = phishing -> 1
    assert "http://c.com" not in out.index  # nhãn mâu thuẫn bị loại
    assert len(out) == 2


def test_registered_domain():
    assert registered_domain("https://a.b.example.co.uk/x") == "example.co.uk"
    assert registered_domain("www.uit.edu.vn/x") == "uit.edu.vn"
    assert registered_domain("http://1.2.3.4/x")


def test_synthetic_cleaning_drops_junk():
    raw = make_synthetic_raw(40).rename(columns={"URL": "url"})
    assert len(clean_dataset(raw)) < len(raw)
