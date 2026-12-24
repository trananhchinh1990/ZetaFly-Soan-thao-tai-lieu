# Tham khảo: thông số giao diện zetafly (v2.2)

Chỉ đọc khi được giao đổi giao diện hoặc tìm lỗi trong `zetafly.cls`. Soạn nội dung không cần tệp này.

**Nguyên tắc.** Giao diện hoạt động như CSS: mọi kích thước, phông, màu nằm trong **một bảng token** ở đầu `zetafly.cls`, thành phần đọc bằng `\mdtok{khóa}`. Muốn đổi thì đổi token ở một chỗ, trong lớp hoặc bằng `\mdset{khóa=giá trị}` trong `main.tex`. Không suy luận từng trường hợp.

## 1. Bảng token

| Nhóm | Token = giá trị |
|---|---|
| Trang | `trang/le`=1.8cm (cả 4 lề), `trang/headsep`=4pt, `trang/footskip`=16pt, `trang/thuong-hieu`=ZetaFly.com |
| Chữ | A4, 12pt, Times New Roman hoặc Liberation Serif; `chu/doan-cach`=5pt, `chu/gian-dong`=1.08, `chu/ascent`=0.891, `chu/descent`=0.216 |
| Phông | Tiêu đề phần, mục: `\large\bfseries`; tiêu đề con, mục con, lời giải, đáp án, phần đề: `\bfseries`; nguồn: `\itshape`; bảng rộng: `\small` |
| Co giãn | `khoi/gian`=0.2, `khoi/co`=0.1: lề k thành `k plus 0.2k minus 0.1k` |
| Tiêu đề phần | `khoi/tieude-phan-chan`=26.4pt (mép trên vùng chữ đến chân dòng đầu), `-duoi`=8.5pt |
| Tiêu đề mục; tiêu đề con; mục con (trên / dưới) | 8.5 / 12pt; 12 / 10pt; 7 / 10pt |
| Khung lý thuyết | trên 6pt, dưới 7pt; `khung/vien`=0.45pt, `bo-goc`=1mm, `dem-ngang`=2.5mm, `dem-doc`=2mm |
| Bảng | trên 6pt, dưới 5pt; `bang/gian-dong`=1.3, `cach-cot`=6pt, `vien`=0.4pt; `bangrong/gian-dong`=1.45, `cach-cot`=4pt |
| Hình; câu; lời giải; phần đề | 6 / 6pt; trên 7pt; 7 / 7pt; 7 / 7pt |
| Đáp án | trên 13pt, dưới 10pt; `dapan/tieu-de`=BẢNG ĐÁP ÁN, `ghichu-1..3` (0,25 / 1,0 / 0,5 điểm) |
| Màu màn hình | `khung-nen`=blue!5, `khung-vien`=blue!35; bìa (RGB): nền 214,236,238, đậm 0,98,112, vừa 38,150,160, chữ 28,40,48, nhấn 232,110,60 |
| Màu `[in]` | `khung-nen`=black!4, `khung-vien`=black!55; bìa (gray): 0.93 / 0.25 / 0.45 / 0 / 0.1 |
| Câu hỏi | Nhãn `Ví dụ`, `Bài`, `Câu` đậm, sau là `\quad`; `cau/cach-pa`=1em; `cau/dung-gv`=gachchan |
| Lời giải | `loigiai/tieu-de`=Lời giải, đậm, căn giữa |

## 2. Mô hình khối
- Mỗi khối có lề trên và lề dưới. Hai lề kề nhau **gộp lại**, lấy số lớn hơn (`\addvspace`).
- `\parskip` được trừ đi; dùng strut để đo từ chân dòng đến ascent/descent của phông.

## 3. Giới hạn và kết quả đo
- `chu/ascent`, `chu/descent` đo cho Times/Liberation. Đổi phông thì đo lại.
- Vì `\raggedbottom`, phần giãn gần như không có tác dụng, chỉ phần co có tác dụng.
- Bảng dùng `tabular` với `\everycr`. Đã bỏ `tabularray` vì mỗi lượt mất 2–4 phút; nay 3 bản × 2 lượt của Chương III (145, 57, 145 trang) mất 14 giây.
- Đo trên Chương III: trên tiêu đề phần 22,28pt; dưới tiêu đề 10,75–11,54pt; khung lý thuyết 7,78pt.
