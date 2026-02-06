# CCCD Scanner 🇻🇳

Công cụ quét mã QR từ **Căn cước công dân (CCCD)** Việt Nam.

## ✨ Tính năng

- 📷 Quét mã QR từ ảnh (JPG, PNG, BMP, ...)
- 🎥 Quét mã QR từ webcam (real-time)
- 📊 Phân tích và trích xuất thông tin:
  - Số CCCD (12 số)
  - Số CMND cũ (9 số)
  - Họ và tên
  - Ngày sinh
  - Giới tính
  - Địa chỉ thường trú
  - Ngày cấp
- 💾 Xuất dữ liệu ra JSON/CSV
- 🔧 CLI dễ sử dụng

## 📦 Cài đặt

### Từ source

```bash
# Clone repository
git clone https://github.com/example/cccd-scanner.git
cd cccd-scanner

# Cài đặt dependencies
pip install -r requirements.txt

# Cài đặt package (development mode)
pip install -e .
```

### Từ PyPI (sắp có)

```bash
pip install cccd-scanner
```

## 🚀 Sử dụng

### Command Line Interface (CLI)

```bash
# Quét mã QR từ ảnh
cccd-scanner scan anh_cccd.jpg

# Quét và lưu ra file JSON cụ thể
cccd-scanner scan anh_cccd.jpg -o thong_tin.json

# Quét từ webcam
cccd-scanner camera

# Chạy demo với dữ liệu mẫu
cccd-scanner demo

# Phân tích chuỗi QR trực tiếp
cccd-scanner parse "001158024485|110419092|Nguyễn Văn A|01011990|Nam|Hà Nội|01012020"
```

### Sử dụng như thư viện Python

```python
from cccd_scanner import scan_qr_from_image, parse_cccd_data, save_to_json

# Quét mã QR từ ảnh
qr_data = scan_qr_from_image("anh_cccd.jpg")
print(f"Dữ liệu QR: {qr_data}")

# Phân tích dữ liệu CCCD
cccd_info = parse_cccd_data(qr_data)
print(f"Họ tên: {cccd_info.ho_ten}")
print(f"Ngày sinh: {cccd_info.ngay_sinh}")
print(f"Tuổi: {cccd_info.get_age()}")

# Lưu ra file JSON
save_to_json(cccd_info, "output.json")
```

### Sử dụng các class và function nâng cao

```python
from cccd_scanner.scanner import scan_all_qr_from_image, scan_qr_from_camera
from cccd_scanner.parser import CCCDInfo, validate_cccd_number
from cccd_scanner.utils import save_to_csv, print_cccd_info

# Quét tất cả mã QR trong ảnh
all_qr = scan_all_qr_from_image("image.jpg")
for qr in all_qr:
    print(f"Loại: {qr.type}, Dữ liệu: {qr.data}")

# Kiểm tra số CCCD hợp lệ
is_valid = validate_cccd_number("001158024485")
print(f"Số CCCD hợp lệ: {is_valid}")

# Quét từ camera
qr_data = scan_qr_from_camera(camera_index=0)
```

## 📁 Cấu trúc dự án

```
ToolCCCD/
├── cccd_scanner/              # Package chính
│   ├── __init__.py           # Exports chính
│   ├── scanner.py            # Module quét mã QR
│   ├── parser.py             # Module phân tích dữ liệu
│   ├── utils.py              # Tiện ích (JSON, CSV, print)
│   └── cli.py                # Command Line Interface
├── tests/                     # Unit tests
│   └── test_parser.py
├── pyproject.toml            # Cấu hình đóng gói (PEP 517)
├── requirements.txt          # Dependencies
├── README.md                 # Tài liệu này
└── LICENSE                   # Giấy phép MIT
```

## 📋 Định dạng mã QR CCCD

Mã QR trên CCCD Việt Nam có định dạng:

```
SốCCCD|SốCMNDCũ|HọTên|NgàySinh|GiớiTính|ĐịaChỉ|NgàyCấp
```

Ví dụ:
```
001158024485|110419092|Đinh Thị Huyền|08101958|Nữ|Khánh Vân, Khánh Hà, Thường Tín, Hà Nội|24042021
```

| Trường | Giá trị | Mô tả |
|--------|---------|-------|
| Số CCCD | 001158024485 | 12 chữ số |
| Số CMND cũ | 110419092 | 9 chữ số |
| Họ tên | Đinh Thị Huyền | Họ và tên đầy đủ |
| Ngày sinh | 08101958 | DD/MM/YYYY |
| Giới tính | Nữ | Nam hoặc Nữ |
| Địa chỉ | Khánh Vân, ... | Địa chỉ thường trú |
| Ngày cấp | 24042021 | DD/MM/YYYY |

## 🛠️ Phát triển

```bash
# Cài đặt dev dependencies
pip install -e ".[dev]"

# Chạy tests
pytest

# Format code
black cccd_scanner/

# Kiểm tra linting
flake8 cccd_scanner/

# Type checking
mypy cccd_scanner/
```

## 📄 License

MIT License - xem file [LICENSE](LICENSE) để biết thêm chi tiết.

## 🤝 Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng tạo Issue hoặc Pull Request.

---

Made with ❤️ by **Đinh Quốc Khánh - KhanhDev** 🇻🇳
