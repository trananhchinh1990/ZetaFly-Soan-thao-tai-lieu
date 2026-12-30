---
name: soan-tai-lieu-hoc-tap
description: Soạn, gộp, sắp xếp lại hoặc đổi giao diện tài liệu học tập môn Toán (lý thuyết, bài tập theo dạng, đề ôn tập) bằng LaTeX, khổ A4, có bản giáo viên và bản học sinh.
---

# Kĩ năng: soạn tài liệu học tập

Dùng cho chuyên đề, tài liệu theo chương hoặc theo bài, bộ bài tập, đề ôn tập.

## Việc → Đọc

| Việc | Đọc |
|---|---|
| Soạn mới, thêm bài, sắp xếp lại | [`QUY_TAC_NOI_DUNG_CAU_TRUC.md`](QUY_TAC_NOI_DUNG_CAU_TRUC.md), [`QUY_TAC_GIAO_DIEN_ZETAFLY.md`](QUY_TAC_GIAO_DIEN_ZETAFLY.md), mẫu [`bai_mau.tex`](mau/parts/bai_mau.tex) |
| Chỉ soạn đề ôn tập | [`QUY_TAC_GIAO_DIEN_ZETAFLY.md`](QUY_TAC_GIAO_DIEN_ZETAFLY.md), mẫu [`de_mau.tex`](mau/parts/de_mau.tex) |
| Sửa vài câu trong tài liệu có sẵn | Không cần đọc thêm; viết theo đúng kiểu câu bên cạnh |
| Rà toán | [`../RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md) |
| Đổi giao diện (khi được giao) | [`THAM_KHAO_GIAO_DIEN.md`](THAM_KHAO_GIAO_DIEN.md) |
| Đưa gói MathDB (của Mathtools) vào tài liệu | Mục "Nhập gói MathDB" bên dưới |

## Làm
1. `cp -r tai-lieu-hoc-tap/mau <dự án>`. Không sửa `zetafly.cls`.
2. Khai báo bìa trong `parts/bia.tex`; dòng đầu trang trong `main.tex` và `main_hocsinh.tex`. Thêm tệp mới trong `parts/` thì thêm `\input` vào **cả hai** tệp main.
3. Viết nội dung vào `parts/`, mỗi lượt một dạng. Kiểm nhanh sau mỗi lượt: `python3 kiem.py <dự án> --nhanh`.
4. Kiểm đủ, biên dịch cả hai bản: `python3 kiem.py <dự án>`. Phải 0 LOI.
5. Giải lại độc lập mọi câu mới hoặc câu có sửa; rà toán.
6. Nhìn trang, rồi giao: PDF giáo viên, PDF học sinh, gói nguồn. Tên tệp có số phiên bản.

`parts/dapan.tex` (phụ lục đáp án bản học sinh) do `kiem.py` tự sinh từ `\True` và `\shortans`. Không viết, không sửa tay.

## Nhập gói MathDB
```bash
python3 tai-lieu-hoc-tap/cong-cu/nhap_mathdb.py <gói MathDB> <dự án> --ten bai1
```
- Đổi câu hỏi sang `\choice`, `\choiceTF`, `\shortans`, `\loigiai`; chép hình; tự thêm `\input` vào hai tệp main; giữ mã câu. Không gõ lại câu bằng tay.
- Nhận cả gói cũ (nhãn đúng gạch chân) và gói kiểu mới (`\mdphuongan`, `\mdmenhde`, đáp án ở `%[answer]`). `cong-cu/doc_cau.py` là bản chép nguyên văn từ Mathtools, không sửa ở đây.
- Gói có "Dạng 1, 2…" thành bài theo dạng; gói có PHẦN I, II, III thành đề ôn tập.
- Công cụ tự so công thức và chữ với gói gốc. **LOI** là có câu mất nội dung hoặc thiếu đáp án, phải sửa. **XEM** gồm cả lỗi nguồn mà Mathtools còn để ngỏ: hỏi người dùng, không tự quyết.
- Sau đó mới sắp dạng, chọn ví dụ mẫu, thêm lý thuyết theo quy tắc nội dung.

## Tự kiểm
- Mỗi `\choice` có đúng 4 phương án và **đúng 1** `\True`; `\choiceTF` đủ 4 ý.
- Đáp án trong `\loigiai` khớp `\True`, `\shortans`.
- Mã câu trong `\begin{ex}{mã}` không trùng; số câu liên tục trong một dạng.
- Mọi `{` có `}`; không có lệnh nằm ngoài bảng lệnh.
