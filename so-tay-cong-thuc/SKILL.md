---
name: soan-so-tay-cong-thuc
description: Soạn hoặc chỉnh sửa sổ tay công thức môn Toán bằng LaTeX, khổ A5, có bìa trước và bìa sau, bản in A4 gấp đôi.
---

# Kĩ năng: soạn sổ tay công thức

Dùng cho sổ tay tra cứu công thức, định lí, bảng giá trị; không có bài tập. Đề thi, chuyên đề, bài tập dùng kĩ năng `tai-lieu-hoc-tap`.

## Việc → Đọc

| Việc | Đọc |
|---|---|
| Soạn mới, thêm mục | [`QUY_TAC_SO_TAY_CONG_THUC.md`](QUY_TAC_SO_TAY_CONG_THUC.md), mẫu [`mau/noidung.tex`](mau/noidung.tex) |
| Sửa vài chỗ trong sổ có sẵn | Không cần đọc thêm; viết theo đúng kiểu mục bên cạnh |
| Rà toán | [`../RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md) |
| Đổi giao diện, làm bìa, sửa lỗi dàn trang, đề xuất thiết kế | [`THAM_KHAO.md`](THAM_KHAO.md) |

## Làm
1. `cp -r so-tay-cong-thuc/mau <dự án>`. Không đổi tên tệp.
2. Điền `thongtin.tex`; sửa tên lớp, tên chủ đề, hình trong `bia.tex`, `biasau.tex`.
3. Thay nội dung mẫu trong `noidung.tex`, mỗi lượt một mục. Kiểm nhanh: `python3 kiem.py <dự án> --nhanh`.
4. Kiểm đủ, tự biên dịch 3 lần: `python3 kiem.py <dự án>`. Phải 0 LOI; dòng XEM là chỗ cần nhìn lại.
5. Rà toán, gửi báo cáo cho người dùng duyệt.
6. Bản in gấp đôi, trong thư mục dự án: `xelatex ghichu_trang.tex`, rồi `xelatex booklet.tex`.
7. Giao đủ 3 tệp: PDF A5, PDF A4 in gấp đôi, gói nguồn `.zip`.

## Tự kiểm
- Nhãn đi liền nội dung; không có câu dẫn cụt; không gạch ngang đầu dòng.
- Phân số trong dòng chữ viết a/b; phép nhân `\cdot` hoặc viết liền.
- Bảng dữ liệu dùng `stthe`, bảng xét dấu dùng `\stxetdau`.
- Mỗi mệnh đề đủ điều kiện (mẫu khác 0, thứ tự nghiệm, biến thuộc tập nào).
- Mọi `{` có `}`; không có lệnh nằm ngoài bảng lệnh và tệp mẫu.
