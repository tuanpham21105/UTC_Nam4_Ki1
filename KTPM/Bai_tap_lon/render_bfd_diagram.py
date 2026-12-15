#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tạo sơ đồ BFD (Business Function Diagram) cho các chức năng của Giáo viên:
- Phong cách trắng đen (B&W) đơn giản, chuẩn mực, thẩm mỹ cao.
- Nút gốc ở trên cùng.
- 5 nhóm chức năng trình bày theo hàng ngang dưới nút gốc.
- Các chức năng lá trình bày theo cột dọc dưới từng nút nhóm chức năng.
- Không có mã ID.
- Kích thước vừa vặn trang A4, dễ đọc rõ ràng khi in ấn hoặc xem tài liệu.
"""

import subprocess
import os
import shutil

def generate_bw_bfd_svg():
    width = 1520
    height = 680

    svg = []
    svg.append(f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, \'Helvetica Neue\', Arial, sans-serif">')

    # Background
    svg.append(f'<rect width="{width}" height="{height}" fill="#FFFFFF" />')

    # Outer border (khung viền thanh lịch)
    svg.append(f'<rect x="15" y="15" width="{width-30}" height="{height-30}" rx="10" fill="#FFFFFF" stroke="#000000" stroke-width="1.5" />')

    # ================= 1. NÚT GỐC (ROOT NODE) =================
    root_w = 460
    root_h = 54
    root_x = (width - root_w) // 2
    root_y = 35

    svg.append(f'''
    <!-- ROOT NODE -->
    <rect x="{root_x}" y="{root_y}" width="{root_w}" height="{root_h}" rx="6" fill="#F8FAFC" stroke="#000000" stroke-width="2" />
    <text x="{width//2}" y="{root_y + 34}" fill="#000000" font-size="17" font-weight="800" text-anchor="middle" letter-spacing="0.5">
        CÁC CHỨC NĂNG DÀNH CHO GIÁO VIÊN
    </text>
    ''')

    # ================= 2. 5 NHÓM CHỨC NĂNG (HÀNG NGANG) =================
    # Dữ liệu 5 nhóm và các chức năng lá (không có ID)
    groups = [
        {
            "title": "Quản lý tài khoản &amp; phiên",
            "leaves": [
                "Đăng nhập hệ thống",
                "Đăng xuất an toàn",
                "Quản lý tài khoản cá nhân"
            ]
        },
        {
            "title": "Quản lý lớp &amp; học viên",
            "leaves": [
                "Xem danh sách lớp học",
                "Quản lý thành viên lớp học"
            ]
        },
        {
            "title": "Quản lý &amp; tổ chức bài tập",
            "leaves": [
                "Quản lý danh sách bài tập",
                "Tạo bài tập mới đa kỹ năng",
                "Mở bài tập (Giao bài / Nháp)",
                "Khóa bài tập (Đóng bài sớm)",
                "Quản lý lần làm &amp; nộp lại"
            ]
        },
        {
            "title": "Chấm bài &amp; hỗ trợ AI",
            "leaves": [
                "Chấm bài tự luận (Writing)",
                "Hỗ trợ chấm chữa bằng AI",
                "Hỗ trợ chấm bài Viết bằng AI",
                "Hỗ trợ chấm bài Nói bằng AI",
                "Chấm tự động bài Đọc",
                "Chấm tự động bài Nghe"
            ]
        },
        {
            "title": "Quản lý điểm số &amp; báo cáo",
            "leaves": [
                "Tra cứu điểm số học viên",
                "Quản lý điểm &amp; sửa điểm",
                "Đánh giá năng lực học viên",
                "Theo dõi tiến độ học tập",
                "Xem báo cáo &amp; thống kê"
            ]
        }
    ]

    col_w = 268
    col_gap = 22
    start_x = (width - (5 * col_w + 4 * col_gap)) // 2
    group_y = 135
    group_h = 48

    y_bus_root = 105  # Đường ngang phân phối từ nút gốc

    # Vẽ đường nối từ Root xuống đường ngang phân phối
    svg.append(f'''
    <!-- ROOT CONNECTOR LINES -->
    <path d="M {width//2} {root_y + root_h} V {y_bus_root}" stroke="#000000" stroke-width="1.8" fill="none" />
    ''')

    # Tọa độ tâm các cột
    col_centers = [start_x + i * (col_w + col_gap) + col_w // 2 for i in range(5)]

    # Đường bus ngang nối cả 5 cột
    svg.append(f'''
    <path d="M {col_centers[0]} {y_bus_root} H {col_centers[4]}" stroke="#000000" stroke-width="1.8" fill="none" />
    ''')

    # Vẽ từng cột: Nhóm chức năng (ở trên) và các chức năng lá (cột dọc ở dưới)
    leaf_w = 246
    leaf_h = 44
    leaf_gap = 12
    leaf_start_y = group_y + group_h + 30

    for i, g in enumerate(groups):
        cx = col_centers[i]
        gx = cx - col_w // 2
        
        # Đường từ bus ngang xuống Group Box
        svg.append(f'''
        <path d="M {cx} {y_bus_root} V {group_y}" stroke="#000000" stroke-width="1.8" fill="none" />
        ''')

        # Group Box (Hàng ngang)
        svg.append(f'''
        <!-- GROUP {i+1} -->
        <rect x="{gx}" y="{group_y}" width="{col_w}" height="{group_h}" rx="5" fill="#F1F5F9" stroke="#000000" stroke-width="1.8" />
        <text x="{cx}" y="{group_y + 29}" fill="#000000" font-size="13.5" font-weight="700" text-anchor="middle">
            {g["title"]}
        </text>
        ''')

        # Trục dọc từ Group Box xuống các lá
        num_leaves = len(g["leaves"])
        last_leaf_mid_y = leaf_start_y + (num_leaves - 1) * (leaf_h + leaf_gap) + leaf_h // 2

        # Cách nối chuẩn BFD: Trục dọc đi từ đáy Group Box thẳng xuống nối các lá
        svg.append(f'''
        <path d="M {cx} {group_y + group_h} V {last_leaf_mid_y}" stroke="#000000" stroke-width="1.5" fill="none" />
        ''')

        # Vẽ từng lá xếp thành CỘT DỌC
        lx = cx - leaf_w // 2
        for j, leaf in enumerate(g["leaves"]):
            ly = leaf_start_y + j * (leaf_h + leaf_gap)
            
            # Leaf Box
            svg.append(f'''
            <rect x="{lx}" y="{ly}" width="{leaf_w}" height="{leaf_h}" rx="4" fill="#FFFFFF" stroke="#000000" stroke-width="1.4" />
            <text x="{cx}" y="{ly + 27}" fill="#000000" font-size="12.5" font-weight="600" text-anchor="middle">
                {leaf}
            </text>
            ''')

    svg.append('</svg>')
    return '\n'.join(svg)

if __name__ == '__main__':
    svg_data = generate_bw_bfd_svg()
    
    # Save SVG
    os.makedirs('diagrams', exist_ok=True)
    os.makedirs('images', exist_ok=True)
    svg_path = 'diagrams/so_do_chuc_nang_giao_vien.svg'
    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print(f"Generated SVG at {svg_path}")

    # Convert to PNG using rsvg-convert (high quality)
    png_path_images = 'images/so_do_chuc_nang_giao_vien.png'
    png_path_root = 'so_do_chuc_nang_giao_vien.png'
    
    cmd = ['rsvg-convert', '-f', 'png', '-d', '150', '-p', '150', '-o', png_path_images, svg_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(f"Successfully converted to PNG at {png_path_images}")
        shutil.copy(png_path_images, png_path_root)
        print(f"Copied PNG to {png_path_root}")
    else:
        print(f"Error converting to PNG: {res.stderr}")
