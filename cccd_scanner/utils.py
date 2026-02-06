# -*- coding: utf-8 -*-
"""
Module tiện ích
Chứa các hàm hỗ trợ xuất/nhập dữ liệu và hiển thị
"""

import json
import os
from typing import Optional, Union
from .parser import CCCDInfo


def print_cccd_info(cccd_info: Union[CCCDInfo, dict], show_raw: bool = False) -> None:
    """
    In thông tin CCCD ra màn hình với định dạng đẹp
    
    Args:
        cccd_info: Đối tượng CCCDInfo hoặc dictionary chứa thông tin CCCD
        show_raw: Hiển thị cả dữ liệu gốc (ngày sinh raw, ngày cấp raw)
    """
    # Chuyển đổi sang dict nếu là CCCDInfo
    if isinstance(cccd_info, CCCDInfo):
        data = cccd_info.to_dict()
    else:
        data = cccd_info
    
    print("\n" + "="*55)
    print("        THÔNG TIN CĂN CƯỚC CÔNG DÂN")
    print("="*55)
    print(f"  Số CCCD:        {data.get('so_cccd', 'N/A')}")
    print(f"  Số CMND cũ:     {data.get('so_cmnd_cu', 'N/A')}")
    print(f"  Họ và tên:      {data.get('ho_ten', 'N/A')}")
    print(f"  Ngày sinh:      {data.get('ngay_sinh', 'N/A')}")
    print(f"  Giới tính:      {data.get('gioi_tinh', 'N/A')}")
    print(f"  Địa chỉ:        {data.get('dia_chi', 'N/A')}")
    print(f"  Ngày cấp:       {data.get('ngay_cap', 'N/A')}")
    
    if show_raw:
        print("-"*55)
        print(f"  Ngày sinh (raw): {data.get('ngay_sinh_raw', 'N/A')}")
        print(f"  Ngày cấp (raw):  {data.get('ngay_cap_raw', 'N/A')}")
    
    # Hiển thị tuổi nếu là CCCDInfo
    if isinstance(cccd_info, CCCDInfo):
        age = cccd_info.get_age()
        if age > 0:
            print(f"  Tuổi hiện tại:  {age}")
    
    print("="*55 + "\n")


def save_to_json(
    cccd_info: Union[CCCDInfo, dict], 
    output_path: str = "output.json",
    pretty: bool = True
) -> str:
    """
    Lưu thông tin CCCD ra file JSON
    
    Args:
        cccd_info: Đối tượng CCCDInfo hoặc dictionary
        output_path: Đường dẫn file JSON đầu ra
        pretty: Định dạng JSON đẹp với indent
        
    Returns:
        Đường dẫn tuyệt đối đến file đã lưu
    """
    # Chuyển đổi sang dict nếu là CCCDInfo
    if isinstance(cccd_info, CCCDInfo):
        data = cccd_info.to_dict()
    else:
        data = cccd_info
    
    # Tạo thư mục nếu cần
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Ghi file JSON
    with open(output_path, 'w', encoding='utf-8') as f:
        if pretty:
            json.dump(data, f, ensure_ascii=False, indent=4)
        else:
            json.dump(data, f, ensure_ascii=False)
    
    abs_path = os.path.abspath(output_path)
    print(f"Đã lưu thông tin vào file: {abs_path}")
    return abs_path


def load_from_json(json_path: str) -> Optional[CCCDInfo]:
    """
    Đọc thông tin CCCD từ file JSON
    
    Args:
        json_path: Đường dẫn file JSON
        
    Returns:
        Đối tượng CCCDInfo hoặc None nếu không thể đọc
        
    Raises:
        FileNotFoundError: Khi không tìm thấy file
        json.JSONDecodeError: Khi file không phải JSON hợp lệ
    """
    if not os.path.exists(json_path):
        raise FileNotFoundError(f"Không tìm thấy file: {json_path}")
    
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Tạo CCCDInfo từ dictionary
    try:
        cccd_info = CCCDInfo(
            so_cccd=data.get('so_cccd', ''),
            so_cmnd_cu=data.get('so_cmnd_cu', ''),
            ho_ten=data.get('ho_ten', ''),
            ngay_sinh=data.get('ngay_sinh', ''),
            ngay_sinh_raw=data.get('ngay_sinh_raw', ''),
            gioi_tinh=data.get('gioi_tinh', ''),
            dia_chi=data.get('dia_chi', ''),
            ngay_cap=data.get('ngay_cap', ''),
            ngay_cap_raw=data.get('ngay_cap_raw', '')
        )
        return cccd_info
    except Exception as e:
        print(f"Lỗi khi parse dữ liệu: {e}")
        return None


def save_to_csv(
    cccd_list: list,
    output_path: str = "output.csv"
) -> str:
    """
    Lưu danh sách thông tin CCCD ra file CSV
    
    Args:
        cccd_list: Danh sách các CCCDInfo hoặc dictionary
        output_path: Đường dẫn file CSV đầu ra
        
    Returns:
        Đường dẫn tuyệt đối đến file đã lưu
    """
    import csv
    
    if not cccd_list:
        raise ValueError("Danh sách CCCD trống")
    
    # Lấy headers từ item đầu tiên
    first_item = cccd_list[0]
    if isinstance(first_item, CCCDInfo):
        headers = list(first_item.to_dict().keys())
    else:
        headers = list(first_item.keys())
    
    # Tạo thư mục nếu cần
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Ghi file CSV
    with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        
        for item in cccd_list:
            if isinstance(item, CCCDInfo):
                writer.writerow(item.to_dict())
            else:
                writer.writerow(item)
    
    abs_path = os.path.abspath(output_path)
    print(f"Đã lưu {len(cccd_list)} bản ghi vào file: {abs_path}")
    return abs_path


def format_for_display(cccd_info: Union[CCCDInfo, dict]) -> str:
    """
    Định dạng thông tin CCCD thành chuỗi hiển thị
    
    Args:
        cccd_info: Đối tượng CCCDInfo hoặc dictionary
        
    Returns:
        Chuỗi đã định dạng
    """
    if isinstance(cccd_info, CCCDInfo):
        data = cccd_info.to_dict()
    else:
        data = cccd_info
    
    lines = [
        f"Số CCCD: {data.get('so_cccd', 'N/A')}",
        f"Họ tên: {data.get('ho_ten', 'N/A')}",
        f"Ngày sinh: {data.get('ngay_sinh', 'N/A')}",
        f"Giới tính: {data.get('gioi_tinh', 'N/A')}",
        f"Địa chỉ: {data.get('dia_chi', 'N/A')}"
    ]
    
    return " | ".join(lines)
