"""Đọc và làm sạch dataset PhiUSIIL; đổi nhãn về quy ước nội bộ.

Nhãn gốc PhiUSIIL: 1 = hợp lệ, 0 = phishing.
Nhãn nội bộ     : 0 = Legitimate, 1 = Phishing.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import pandas as pd

from src.feature_extraction import has_scheme

PHIUSIIL_LABEL_MAPPING = {0: 1, 1: 0}  # nhãn gốc -> nhãn nội bộ
LABEL_NAMES = {0: "Legitimate", 1: "Phishing"}
RAW_URL_COLUMN = "URL"
RAW_LABEL_COLUMN = "label"
MAX_URL_LENGTH = 2048
_ALLOWED_SCHEMES = ("http://", "https://", "ftp://")


def inspect_url(url) -> tuple[bool, str]:
    """Kiểm tra URL có đủ điều kiện để trích feature không. Trả về (hợp lệ, lý do).

    Hạn chế đã biết: URL thiếu scheme nhưng có "://" trong query bị coi là malformed.
    """
    if not isinstance(url, str):
        return False, "không phải chuỗi"
    value = url.strip()
    if not value:
        return False, "rỗng"
    if len(value) > MAX_URL_LENGTH:
        return False, f"dài hơn {MAX_URL_LENGTH} ký tự"
    if any(ch.isspace() for ch in value):
        return False, "chứa khoảng trắng"
    if has_scheme(value):
        if not value.lower().startswith(_ALLOWED_SCHEMES):
            return False, "scheme không được hỗ trợ"
        rest = value.split("://", 1)[1]
    else:
        if "://" in value:
            return False, "thiếu scheme nhưng chứa '://' (malformed)"
        rest = value
    host = rest.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
    host = host.rsplit("@", 1)[-1]
    if not host or host.startswith("."):
        return False, "không có hostname"
    return True, "ok"


@lru_cache(maxsize=1)
def _tld_extractor():
    import tldextract

    return tldextract.TLDExtract(suffix_list_urls=(), cache_dir=None)  # offline, dùng danh sách đi kèm


def registered_domain(url: str) -> str:
    """Registered domain (vd. 'example.co.uk') dùng làm nhóm khi chia dữ liệu."""
    value = url.strip()
    ext = _tld_extractor()(value if has_scheme(value) else "//" + value)
    if ext.top_domain_under_public_suffix:
        return ext.top_domain_under_public_suffix.lower()
    return (ext.domain or ext.suffix or value).lower()


def load_raw_dataset(path: str | Path) -> pd.DataFrame:
    """Đọc CSV gốc, trả về DataFrame hai cột url, label (nhãn nội bộ), đã làm sạch."""
    raw = pd.read_csv(path, usecols=[RAW_URL_COLUMN, RAW_LABEL_COLUMN])
    return clean_dataset(raw.rename(columns={RAW_URL_COLUMN: "url", RAW_LABEL_COLUMN: "label"}))


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Đảo nhãn, bỏ dòng thiếu/malformed, bỏ URL trùng (URL trùng khác nhãn bị loại hết)."""
    out = df[["url", "label"]].dropna().copy()
    out["url"] = out["url"].astype(str).str.strip()
    out["label"] = pd.to_numeric(out["label"], errors="coerce")
    out = out[out["label"].isin(PHIUSIIL_LABEL_MAPPING)]
    out["label"] = out["label"].astype(int).map(PHIUSIIL_LABEL_MAPPING)
    out = out[[inspect_url(u)[0] for u in out["url"]]]
    conflict = out.groupby("url")["label"].nunique()
    out = out[~out["url"].isin(conflict[conflict > 1].index)]
    out = out.drop_duplicates(subset="url")
    return out.reset_index(drop=True)
