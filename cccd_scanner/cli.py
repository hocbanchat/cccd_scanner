# -*- coding: utf-8 -*-
"""
CLI - Giao diện dòng lệnh cho CCCD Scanner
Cung cấp các lệnh để quét và xử lý thông tin CCCD
"""

import argparse
import sys
import os

# Thêm thư mục cha vào path để import module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cccd_scanner.scanner import scan_qr_from_image, scan_qr_from_camera
from cccd_scanner.parser import parse_cccd_data
from cccd_scanner.utils import print_cccd_info, save_to_json


def create_parser():
    """Tạo parser cho command line arguments"""
    parser = argparse.ArgumentParser(
        prog='cccd-scanner',
        description='Công cụ quét mã QR từ Căn cước công dân Việt Nam',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ sử dụng:
  cccd-scanner scan image.jpg              Quét mã QR từ ảnh
  cccd-scanner scan image.jpg -o info.json Quét và lưu ra file JSON
  cccd-scanner camera                       Quét từ webcam
  cccd-scanner demo                         Chạy demo với dữ liệu mẫu
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Các lệnh có sẵn')
    
    # Lệnh scan - quét từ ảnh
    scan_parser = subparsers.add_parser('scan', help='Quét mã QR từ ảnh')
    scan_parser.add_argument(
        'image',
        type=str,
        help='Đường dẫn đến file ảnh chứa mã QR'
    )
    scan_parser.add_argument(
        '-o', '--output',
        type=str,
        default='output.json',
        help='Đường dẫn file JSON đầu ra (mặc định: output.json)'
    )
    scan_parser.add_argument(
        '--raw',
        action='store_true',
        help='Hiển thị cả dữ liệu raw'
    )
    
    # Lệnh camera - quét từ webcam
    camera_parser = subparsers.add_parser('camera', help='Quét mã QR từ webcam')
    camera_parser.add_argument(
        '-c', '--camera-index',
        type=int,
        default=0,
        help='Index của camera (mặc định: 0)'
    )
    camera_parser.add_argument(
        '-o', '--output',
        type=str,
        default='output.json',
        help='Đường dẫn file JSON đầu ra'
    )
    
    # Lệnh demo - chạy demo
    demo_parser = subparsers.add_parser('demo', help='Chạy demo với dữ liệu mẫu')
    demo_parser.add_argument(
        '-o', '--output',
        type=str,
        default='output.json',
        help='Đường dẫn file JSON đầu ra'
    )
    
    # Lệnh parse - phân tích chuỗi QR
    parse_parser = subparsers.add_parser('parse', help='Phân tích chuỗi dữ liệu QR')
    parse_parser.add_argument(
        'data',
        type=str,
        help='Chuỗi dữ liệu QR cần phân tích'
    )
    parse_parser.add_argument(
        '-o', '--output',
        type=str,
        help='Đường dẫn file JSON đầu ra (tùy chọn)'
    )
    
    return parser


def cmd_scan(args):
    """Xử lý lệnh scan"""
    print(f"Đang quét mã QR từ ảnh: {args.image}")
    
    try:
        qr_data = scan_qr_from_image(args.image)
        
        if not qr_data:
            print("Không tìm thấy mã QR trong ảnh!")
            return 1
        
        print(f"Dữ liệu mã QR: {qr_data}")
        
        cccd_info = parse_cccd_data(qr_data)
        print_cccd_info(cccd_info, show_raw=args.raw)
        save_to_json(cccd_info, args.output)
        
        return 0
        
    except FileNotFoundError as e:
        print(f"Lỗi: {e}")
        return 1
    except ValueError as e:
        print(f"Lỗi: {e}")
        return 1
    except Exception as e:
        print(f"Lỗi không xác định: {e}")
        return 1


def cmd_camera(args):
    """Xử lý lệnh camera"""
    try:
        qr_data = scan_qr_from_camera(args.camera_index)
        
        if not qr_data:
            print("Không quét được mã QR!")
            return 1
        
        print(f"Dữ liệu mã QR: {qr_data}")
        
        cccd_info = parse_cccd_data(qr_data)
        print_cccd_info(cccd_info)
        save_to_json(cccd_info, args.output)
        
        return 0
        
    except ValueError as e:
        print(f"Lỗi: {e}")
        return 1
    except Exception as e:
        print(f"Lỗi không xác định: {e}")
        return 1


def cmd_demo(args):
    """Xử lý lệnh demo"""
    print("--- DEMO với dữ liệu mẫu ---")
    demo_data = "001158024485|110419092|Đinh Thị Huyền|08101958|Nữ|Khánh Vân, Khánh Hà, Thường Tín, Hà Nội|24042021"
    
    try:
        cccd_info = parse_cccd_data(demo_data)
        print_cccd_info(cccd_info, show_raw=True)
        save_to_json(cccd_info, args.output)
        return 0
    except Exception as e:
        print(f"Lỗi: {e}")
        return 1


def cmd_parse(args):
    """Xử lý lệnh parse"""
    try:
        cccd_info = parse_cccd_data(args.data)
        print_cccd_info(cccd_info)
        
        if args.output:
            save_to_json(cccd_info, args.output)
        
        return 0
    except ValueError as e:
        print(f"Lỗi: {e}")
        return 1


def main():
    """Hàm chính CLI"""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 0
    
    # Dispatch lệnh
    commands = {
        'scan': cmd_scan,
        'camera': cmd_camera,
        'demo': cmd_demo,
        'parse': cmd_parse
    }
    
    handler = commands.get(args.command)
    if handler:
        return handler(args)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())
