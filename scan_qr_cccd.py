# -*- coding: utf-8 -*-
"""
Tool quét mã QR từ ảnh CCCD (Căn cước công dân) Việt Nam
Trích xuất thông tin: Số CCCD, Số CMND cũ, Họ tên, Ngày sinh, Giới tính, Địa chỉ, Ngày cấp
"""

import cv2
from pyzbar.pyzbar import decode
import json
import sys
import os

def scan_qr_from_image(image_path):
    """
    Quét mã QR từ ảnh và trả về dữ liệu
    
    Args:
        image_path: Đường dẫn đến file ảnh chứa mã QR
        
    Returns:
        Dữ liệu mã QR dạng string hoặc None nếu không tìm thấy
    """
    # Kiểm tra file tồn tại
    if not os.path.exists(image_path):
        print(f"Lỗi: Không tìm thấy file ảnh: {image_path}")
        return None
    
    # Đọc ảnh
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Lỗi: Không thể đọc file ảnh: {image_path}")
        return None
    
    # Giải mã mã QR
    decoded_objects = decode(image)
    
    if not decoded_objects:
        print("Không tìm thấy mã QR trong ảnh!")
        return None
    
    # Lấy dữ liệu từ mã QR đầu tiên
    qr_data = decoded_objects[0].data.decode('utf-8')
    return qr_data


def parse_cccd_data(qr_data):
    """
    Phân tích dữ liệu mã QR CCCD
    
    Định dạng: SốCCCD|SốCMNDCũ|HọTên|NgàySinh|GiớiTính|ĐịaChỉ|NgàyCấp
    Ví dụ: 001158024485|110419092|Đinh Thị Huyền|08101958|Nữ|Khánh Vân, Khánh Hà, Thường Tín, Hà Nội|24042021
    
    Args:
        qr_data: Chuỗi dữ liệu từ mã QR
        
    Returns:
        Dictionary chứa thông tin CCCD
    """
    parts = qr_data.split('|')
    
    if len(parts) < 7:
        print(f"Lỗi: Dữ liệu mã QR không đúng định dạng CCCD. Số trường: {len(parts)}")
        return None
    
    # Phân tích ngày sinh (định dạng DDMMYYYY)
    ngay_sinh_raw = parts[3]
    ngay_sinh = format_date(ngay_sinh_raw)
    
    # Phân tích ngày cấp (định dạng DDMMYYYY)
    ngay_cap_raw = parts[6]
    ngay_cap = format_date(ngay_cap_raw)
    
    cccd_info = {
        "so_cccd": parts[0],           # Số CCCD (12 số)
        "so_cmnd_cu": parts[1],        # Số CMND cũ (9 số)
        "ho_ten": parts[2],            # Họ và tên
        "ngay_sinh": ngay_sinh,        # Ngày sinh
        "ngay_sinh_raw": ngay_sinh_raw,# Ngày sinh gốc
        "gioi_tinh": parts[4],         # Giới tính
        "dia_chi": parts[5],           # Địa chỉ thường trú
        "ngay_cap": ngay_cap,          # Ngày cấp CCCD
        "ngay_cap_raw": ngay_cap_raw   # Ngày cấp gốc
    }
    
    return cccd_info


def format_date(date_str):
    """
    Chuyển đổi ngày từ định dạng DDMMYYYY sang DD/MM/YYYY
    
    Args:
        date_str: Chuỗi ngày dạng DDMMYYYY
        
    Returns:
        Chuỗi ngày dạng DD/MM/YYYY
    """
    if len(date_str) == 8:
        day = date_str[0:2]
        month = date_str[2:4]
        year = date_str[4:8]
        return f"{day}/{month}/{year}"
    return date_str


def print_cccd_info(cccd_info):
    """
    In thông tin CCCD ra màn hình
    
    Args:
        cccd_info: Dictionary chứa thông tin CCCD
    """
    print("\n" + "="*50)
    print("     THÔNG TIN CĂN CƯỚC CÔNG DÂN")
    print("="*50)
    print(f"Số CCCD:        {cccd_info['so_cccd']}")
    print(f"Số CMND cũ:     {cccd_info['so_cmnd_cu']}")
    print(f"Họ và tên:      {cccd_info['ho_ten']}")
    print(f"Ngày sinh:      {cccd_info['ngay_sinh']}")
    print(f"Giới tính:      {cccd_info['gioi_tinh']}")
    print(f"Địa chỉ:        {cccd_info['dia_chi']}")
    print(f"Ngày cấp:       {cccd_info['ngay_cap']}")
    print("="*50 + "\n")


def save_to_json(cccd_info, output_path="output.json"):
    """
    Lưu thông tin CCCD ra file JSON
    
    Args:
        cccd_info: Dictionary chứa thông tin CCCD
        output_path: Đường dẫn file JSON đầu ra
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(cccd_info, f, ensure_ascii=False, indent=4)
    print(f"Đã lưu thông tin vào file: {output_path}")


def main():
    """
    Hàm chính để chạy chương trình
    """
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) < 2:
        print("Cách sử dụng: python scan_qr_cccd.py <đường_dẫn_ảnh>")
        print("Ví dụ: python scan_qr_cccd.py cccd_image.jpg")
        
        # Demo với dữ liệu mẫu
        print("\n--- DEMO với dữ liệu mẫu ---")
        demo_data = "001158024485|110419092|Đinh Thị Huyền|08101958|Nữ|Khánh Vân, Khánh Hà, Thường Tín, Hà Nội|24042021"
        cccd_info = parse_cccd_data(demo_data)
        if cccd_info:
            print_cccd_info(cccd_info)
            save_to_json(cccd_info)
        return
    
    image_path = sys.argv[1]
    
    # Quét mã QR từ ảnh
    print(f"Đang quét mã QR từ ảnh: {image_path}")
    qr_data = scan_qr_from_image(image_path)
    
    if qr_data:
        print(f"Dữ liệu mã QR: {qr_data}")
        
        # Phân tích dữ liệu CCCD
        cccd_info = parse_cccd_data(qr_data)
        
        if cccd_info:
            # In thông tin ra màn hình
            print_cccd_info(cccd_info)
            
            # Lưu vào file JSON
            save_to_json(cccd_info)


if __name__ == "__main__":
    main()
