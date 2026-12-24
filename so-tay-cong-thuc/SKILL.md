---
name: soan-so-tay-cong-thuc
description: Soạn hoặc chỉnh sửa sổ tay công thức môn Toán bằng LaTeX, khổ A5, có bìa trước và bìa sau, bản in A4 gấp đôi.
---

# Kĩ năng: soạn sổ tay công thức

Dùng khi sản phẩm là sổ tay tra cứu công thức, định lí, bảng giá trị; không có bài tập. Mẫu tham chiếu: Sổ tay công thức Toán 10, 11, 12.

## Đọc trước
1. [`QUY_TAC_SO_TAY_CONG_THUC.md`](QUY_TAC_SO_TAY_CONG_THUC.md): nội dung, giao diện, dòng lệnh, quy trình, phương án đã bỏ.
2. [`../RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md): cách rà logic toán.
3. [`mau/noidung_mau.tex`](mau/noidung_mau.tex): ví dụ viết đúng cho từng thành phần.

## Làm
1. Chép `mau/` thành thư mục mới, đổi `main_mau.tex` thành `main.tex`, `noidung_mau.tex` thành `noidung.tex` và sửa `\input` tương ứng.
2. Điền tên sách, người biên soạn, liên hệ trong `thongtin.tex`; sửa `bia.tex`, `biasau.tex` theo lớp và chủ đề.
3. Viết nội dung vào `noidung.tex`. Đổi giao diện chỉ trong `sotay.sty`.
4. Biên dịch và kiểm:
```bash
xelatex -no-shell-escape main.tex            # 3 lần
python3 cong-cu/kiem_sotay.py <thư mục dự án>  # phải 0 lỗi
```
5. Rà toán theo `RA_SOAT_TOAN.md`, gửi báo cáo cho người dùng duyệt.
6. Bản in gấp đôi: `xelatex ghichu_trang.tex`, rồi `xelatex booklet.tex`.
7. Giao đủ: PDF A5, PDF A4 in gấp đôi, gói nguồn.

File mẫu ngắn nên công cụ báo vài dòng XEM (chân trang trống ở trang cuối nội dung). Dòng XEM là chỗ cần nhìn lại, không phải lỗi.
