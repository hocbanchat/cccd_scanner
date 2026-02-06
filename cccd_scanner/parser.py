# -*- coding: utf-8 -*-
"""
Module phân tích dữ liệu CCCD
Chuyển đổi chuỗi mã QR thành thông tin có cấu trúc
"""

from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime


@dataclass
class CCCDInfo:
    """
    Thông tin Căn cước công dân
    
    Attributes:
        so_cccd: Số CCCD (12 số)
        so_cmnd_cu: Số CMND cũ (9 số)
        ho_ten: Họ và tên đầy đủ
        ngay_sinh: Ngày sinh (định dạng DD/MM/YYYY)
        ngay_sinh_raw: Ngày sinh gốc (DDMMYYYY)
        gioi_tinh: Giới tính (Nam/Nữ)
        dia_chi: Địa chỉ thường trú
        ngay_cap: Ngày cấp CCCD (định dạng DD/MM/YYYY)
        ngay_cap_raw: Ngày cấp gốc (DDMMYYYY)
    """
    so_cccd: str
    so_cmnd_cu: str
    ho_ten: str
    ngay_sinh: str
    ngay_sinh_raw: str
    gioi_tinh: str
    dia_chi: str
    ngay_cap: str
    ngay_cap_raw: str
    
    def to_dict(self) -> dict:
        """Chuyển đổi sang dictionary"""
        return asdict(self)
    
    def get_age(self) -> int:
        """Tính tuổi hiện tại"""
        try:
            birth_date = datetime.strptime(self.ngay_sinh_raw, "%d%m%Y")
            today = datetime.now()
            age = today.year - birth_date.year
            if (today.month, today.day) < (birth_date.month, birth_date.day):
                age -= 1
            return age
        except ValueError:
            return -1
    
    def is_valid(self) -> bool:
        """Kiểm tra tính hợp lệ của CCCD"""
        # Kiểm tra số CCCD có 12 chữ số
        if not self.so_cccd.isdigit() or len(self.so_cccd) != 12:
            return False
        
        # Kiểm tra giới tính hợp lệ
        if self.gioi_tinh not in ["Nam", "Nữ"]:
            return False
        
        return True


def format_date(date_str: str) -> str:
    """
    Chuyển đổi ngày từ định dạng DDMMYYYY sang DD/MM/YYYY
    
    Args:
        date_str: Chuỗi ngày dạng DDMMYYYY
        
    Returns:
        Chuỗi ngày dạng DD/MM/YYYY
        
    Examples:
        >>> format_date("08101958")
        '08/10/1958'
        >>> format_date("24042021")
        '24/04/2021'
    """
    if len(date_str) == 8 and date_str.isdigit():
        day = date_str[0:2]
        month = date_str[2:4]
        year = date_str[4:8]
        return f"{day}/{month}/{year}"
    return date_str


def parse_date_to_datetime(date_str: str) -> Optional[datetime]:
    """
    Chuyển đổi chuỗi ngày sang đối tượng datetime
    
    Args:
        date_str: Chuỗi ngày dạng DDMMYYYY hoặc DD/MM/YYYY
        
    Returns:
        Đối tượng datetime hoặc None nếu không hợp lệ
    """
    try:
        if "/" in date_str:
            return datetime.strptime(date_str, "%d/%m/%Y")
        elif len(date_str) == 8:
            return datetime.strptime(date_str, "%d%m%Y")
    except ValueError:
        pass
    return None


def parse_cccd_data(qr_data: str) -> Optional[CCCDInfo]:
    """
    Phân tích dữ liệu mã QR CCCD
    
    Định dạng: SốCCCD|SốCMNDCũ|HọTên|NgàySinh|GiớiTính|ĐịaChỉ|NgàyCấp
    Ví dụ: 001158024485|110419092|Đinh Thị Huyền|08101958|Nữ|Khánh Vân, Khánh Hà, Thường Tín, Hà Nội|24042021
    
    Args:
        qr_data: Chuỗi dữ liệu từ mã QR
        
    Returns:
        Đối tượng CCCDInfo chứa thông tin CCCD hoặc None nếu không hợp lệ
        
    Raises:
        ValueError: Khi dữ liệu không đúng định dạng CCCD
    """
    if not qr_data or not isinstance(qr_data, str):
        raise ValueError("Dữ liệu mã QR không hợp lệ")
    
    parts = qr_data.split('|')
    
    if len(parts) < 7:
        raise ValueError(
            f"Dữ liệu mã QR không đúng định dạng CCCD. "
            f"Cần ít nhất 7 trường, nhận được {len(parts)} trường."
        )
    
    # Phân tích ngày sinh
    ngay_sinh_raw = parts[3]
    ngay_sinh = format_date(ngay_sinh_raw)
    
    # Phân tích ngày cấp
    ngay_cap_raw = parts[6]
    ngay_cap = format_date(ngay_cap_raw)
    
    cccd_info = CCCDInfo(
        so_cccd=parts[0],
        so_cmnd_cu=parts[1],
        ho_ten=parts[2],
        ngay_sinh=ngay_sinh,
        ngay_sinh_raw=ngay_sinh_raw,
        gioi_tinh=parts[4],
        dia_chi=parts[5],
        ngay_cap=ngay_cap,
        ngay_cap_raw=ngay_cap_raw
    )
    
    return cccd_info


def validate_cccd_number(cccd_number: str) -> bool:
    """
    Kiểm tra số CCCD có hợp lệ không
    
    Args:
        cccd_number: Số CCCD cần kiểm tra
        
    Returns:
        True nếu hợp lệ, False nếu không
    """
    # Số CCCD phải có đúng 12 chữ số
    if not cccd_number or len(cccd_number) != 12:
        return False
    
    # Phải là số
    if not cccd_number.isdigit():
        return False
    
    # 3 số đầu là mã tỉnh/thành phố (001-096)
    province_code = int(cccd_number[0:3])
    if province_code < 1 or province_code > 96:
        return False
    
    # Số thứ 4 là giới tính + thế kỷ sinh
    gender_century = int(cccd_number[3])
    if gender_century not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]:
        return False
    
    return True
