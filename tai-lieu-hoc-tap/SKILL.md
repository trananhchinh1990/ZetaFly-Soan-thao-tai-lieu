---
name: soan-tai-lieu-hoc-tap
description: Soạn, gộp, sắp xếp lại hoặc đổi giao diện tài liệu học tập môn Toán (lý thuyết, bài tập theo dạng, đề ôn tập) bằng LaTeX, khổ A4, có bản giáo viên và bản học sinh.
---

# Kĩ năng: soạn tài liệu học tập

Dùng khi sản phẩm là chuyên đề, tài liệu theo chương hoặc theo bài, bộ bài tập, đề ôn tập. Mẫu tham chiếu: Toán 12 Chương IV, nguyên hàm và tích phân.

## Đọc trước
1. [`QUY_TAC_NOI_DUNG_CAU_TRUC.md`](QUY_TAC_NOI_DUNG_CAU_TRUC.md): cấu trúc chương, thứ tự câu, đánh số, hai bản.
2. [`QUY_TAC_GIAO_DIEN_ZETAFLY.md`](QUY_TAC_GIAO_DIEN_ZETAFLY.md): thông số giao diện, lệnh, điều cấm.
3. [`../RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md): cách rà logic toán.
4. [`mau/parts/bai_mau.tex`](mau/parts/bai_mau.tex), [`mau/parts/de_mau.tex`](mau/parts/de_mau.tex): ví dụ viết đúng.

## Làm
1. Chép `mau/` thành thư mục mới. Không sửa `zetafly.cls`.
2. Khai báo bìa trong `parts/bia.tex`, dòng đầu trang trong `main.tex` và `main_hocsinh.tex`.
3. Viết nội dung vào `parts/`, chỉ dùng lệnh ngữ nghĩa có trong mẫu.
4. Kiểm và biên dịch:
```bash
python3 cong-cu/lint_giaodien_v2.2.py <thư mục dự án>    # phải 0 vi phạm
xelatex main.tex          # 3 lần
xelatex main_hocsinh.tex  # 3 lần
```
5. Làm đủ mục 8 của quy tắc nội dung rồi mới giao.

## Lệnh thêm của `zf_giaitich.sty`

| Lệnh | Việc |
|---|---|
| `\mddang{Dạng 1. Tên}{DẠNG 1. TÊN}` | Tên dạng, có trong mục lục |
| `\begin{mdkhungpp}{Phương pháp} … \end{mdkhungpp}` | Khung phương pháp, đọc thêm |
| `\loigiaivd{…}` | Lời giải ví dụ mẫu, hiện ở cả hai bản |
| `\mdthe{Mức độ 2}`, `\mdmucgv{…}` | Chỉ in ở bản giáo viên |
| `\mdmuclucdang` | Mục lục đến tên dạng |

`cong-cu/chuyen-tai-lieu-cu/`: năm script chuyển tài liệu kiểu cũ sang lớp `zetafly`. Chúng viết cho cấu trúc tệp của Toán 12 Chương III, nên với tài liệu khác phải đọc và chỉnh trước khi chạy.
