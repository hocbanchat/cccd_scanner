# -*- coding: utf-8 -*-
"""
CCCD Scanner - Công cụ quét mã QR từ Căn cước công dân Việt Nam
"""

__version__ = "1.0.0"
__author__ = "Đinh Quốc Khánh - KhanhDev"

from .scanner import scan_qr_from_image
from .parser import parse_cccd_data, format_date
from .utils import print_cccd_info, save_to_json, load_from_json

__all__ = [
    "scan_qr_from_image",
    "parse_cccd_data", 
    "format_date",
    "print_cccd_info",
    "save_to_json",
    "load_from_json"
]
