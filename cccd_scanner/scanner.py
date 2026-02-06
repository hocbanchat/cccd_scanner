# -*- coding: utf-8 -*-
"""
Module quét mã QR từ ảnh
Sử dụng OpenCV và pyzbar để đọc và giải mã mã QR
"""

import cv2
from pyzbar.pyzbar import decode
import os
from typing import Optional, List
from dataclasses import dataclass


@dataclass
class QRCodeResult:
    """Kết quả quét mã QR"""
    data: str           # Dữ liệu mã QR
    type: str           # Loại mã (QR, barcode, etc.)
    rect: tuple         # Vị trí (x, y, width, height)


def scan_qr_from_image(image_path: str) -> Optional[str]:
    """
    Quét mã QR từ ảnh và trả về dữ liệu
    
    Args:
        image_path: Đường dẫn đến file ảnh chứa mã QR
        
    Returns:
        Dữ liệu mã QR dạng string hoặc None nếu không tìm thấy
        
    Raises:
        FileNotFoundError: Khi không tìm thấy file ảnh
        ValueError: Khi không thể đọc file ảnh
    """
    # Kiểm tra file tồn tại
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Không tìm thấy file ảnh: {image_path}")
    
    # Đọc ảnh
    image = cv2.imread(image_path)
    
    if image is None:
        raise ValueError(f"Không thể đọc file ảnh: {image_path}")
    
    # Giải mã mã QR
    decoded_objects = decode(image)
    
    if not decoded_objects:
        return None
    
    # Lấy dữ liệu từ mã QR đầu tiên
    qr_data = decoded_objects[0].data.decode('utf-8')
    return qr_data


def scan_all_qr_from_image(image_path: str) -> List[QRCodeResult]:
    """
    Quét tất cả mã QR từ ảnh
    
    Args:
        image_path: Đường dẫn đến file ảnh
        
    Returns:
        Danh sách các kết quả quét mã QR
        
    Raises:
        FileNotFoundError: Khi không tìm thấy file ảnh
        ValueError: Khi không thể đọc file ảnh
    """
    # Kiểm tra file tồn tại
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Không tìm thấy file ảnh: {image_path}")
    
    # Đọc ảnh
    image = cv2.imread(image_path)
    
    if image is None:
        raise ValueError(f"Không thể đọc file ảnh: {image_path}")
    
    # Giải mã tất cả mã QR
    decoded_objects = decode(image)
    
    results = []
    for obj in decoded_objects:
        result = QRCodeResult(
            data=obj.data.decode('utf-8'),
            type=obj.type,
            rect=(obj.rect.left, obj.rect.top, obj.rect.width, obj.rect.height)
        )
        results.append(result)
    
    return results


def scan_qr_from_camera(camera_index: int = 0) -> Optional[str]:
    """
    Quét mã QR từ camera (webcam)
    
    Args:
        camera_index: Index của camera (mặc định 0)
        
    Returns:
        Dữ liệu mã QR hoặc None nếu người dùng thoát
    """
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        raise ValueError(f"Không thể mở camera với index: {camera_index}")
    
    print("Đang quét mã QR từ camera... Nhấn 'q' để thoát.")
    
    try:
        while True:
            ret, frame = cap.read()
            
            if not ret:
                break
            
            # Giải mã mã QR từ frame
            decoded_objects = decode(frame)
            
            # Vẽ khung xung quanh mã QR
            for obj in decoded_objects:
                points = obj.polygon
                if len(points) == 4:
                    pts = [(p.x, p.y) for p in points]
                    for i in range(4):
                        cv2.line(frame, pts[i], pts[(i+1) % 4], (0, 255, 0), 3)
                
                # Nếu tìm thấy mã QR, trả về dữ liệu
                qr_data = obj.data.decode('utf-8')
                cap.release()
                cv2.destroyAllWindows()
                return qr_data
            
            # Hiển thị frame
            cv2.imshow('QR Scanner - Nhan Q de thoat', frame)
            
            # Thoát nếu nhấn 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
    
    return None
