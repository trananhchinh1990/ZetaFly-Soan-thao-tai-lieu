# Quy tắc giao diện: lệnh và điều cấm (v2.3)

Tệp `parts/*.tex` chỉ chứa **ngữ nghĩa**: tiêu đề, câu hỏi, phương án, lời giải, bảng, hình, tất cả qua lệnh dưới đây. Cỡ chữ, màu, khoảng cách nằm trong `zetafly.cls`, không chỉnh trong nội dung. Thông số bằng số và cách đổi giao diện: `THAM_KHAO_GIAO_DIEN.md` (chỉ đọc khi được giao đổi giao diện). Không tự sáng tạo, không đề xuất đổi thiết kế khi chưa được hỏi.

## 1. Tùy chọn lớp

| Dòng đầu tệp main | Bản |
|---|---|
| `\documentclass{zetafly}` | Giáo viên: hiện đáp án, lời giải |
| `\documentclass[hocsinh]{zetafly}` | Học sinh: ẩn lời giải bài tập, bảng đáp án, gạch chân |
| `\documentclass[in]{zetafly}` | Màu xám, để in đen trắng |

## 2. Bảng lệnh

| Việc | Lệnh |
|---|---|
| Tên bài, tên đề (sang trang mới) | `\mdparttitle[tên trong mục lục]{TÊN}` |
| Mục A, B | `\mdtheoryheading{A. Lý thuyết}` |
| Mục 1, 2 | `\mdsubtheory{1. Khái niệm}` |
| Tên dạng | `\mddang{Dạng 1. Tên}{DẠNG 1. TÊN}` |
| Mục con ("Ví dụ mẫu", "Bài tập") | `\mdmuccon{…}` |
| Mục con chỉ in ở bản giáo viên | `\mdmucgv{…}` |
| Nhóm bài tập không chia dạng | `\mdnhombt[bai]{Tên}` |
| Khung lý thuyết | `\begin{lythuyet}{mã} … \end{lythuyet}` |
| Khung phương pháp, đọc thêm | `\begin{mdkhungpp}{Phương pháp} … \end{mdkhungpp}` |
| Câu trong bài | `\begin{ex}[Câu 1.2.]{mã} … \end{ex}`; ví dụ mẫu: `[Ví dụ 1.1.]` |
| Câu trong đề (tự đánh số) | `\begin{ex}{mã} … \end{ex}` |
| Bốn phương án (tự chia 4, 2, 1 cột) | `\choice{A}{\True B}{C}{D}` |
| Đúng – sai | `\choiceTF{a}{\True b}{c}{d}` |
| Đáp số trả lời ngắn | `\shortans{…}` |
| Lời giải; lời giải ví dụ mẫu (hiện ở cả hai bản) | `\loigiai{…}`; `\loigiaivd{…}` |
| Mức độ, câu trong bài (chỉ bản giáo viên) | `\mdthe{Mức độ 2}`, mức 1 đến 4 |
| Mức độ, câu trong đề | `\mucdo{NB}`, `\mucdo{TH}`, `\mucdo{VD}` |
| Phần I, II, III của đề | `\mdphande{PHẦN I.}{ghi chú}` |
| Bảng đáp án cuối đề | `\bangdapantudong` |
| Hình; hai cột | `\mdhinh[0.5]{tệp}`; `\mdhaicot{trái}{phải}` |
| Hình TikZ; nhiều hình một hàng, thẳng mốc | `\mdgiua{\input{fig/A}}`; `\hanghinh{\hc{hình}{chú thích}\hspace{8mm}\hc{hình}{chú thích}}` |
| Căn giữa; ghi nguồn; ép vừa dòng | `\mdgiua{…}`; `\mdnguon{…}`; `\mdvua{…}` |
| Bảng số liệu (tự kẻ khung) | `\begin{mdbang}{lcc} … \end{mdbang}`; ô nhiều dòng `\mdo[l]{a\\b}` |
| Bảng trong cột; lưới số không kẻ | `mdbangtrong`; `\begin{mdluoi}{10}` |
| Bảng rộng hết dòng | `\begin{mdbangrong}{\|G{0.23}\|G{0.32}\|Z\|}`; cột trái: `L{0.2}`, `Y` |
| Mục lục đến tên dạng | `\mdmuclucdang` |
| Bìa | `\mdset{bia/...}`, `\renewcommand{\mdbiaminhhoa}{…}`, `\mdbia` |
| Giữ đề đi cùng hình | `\Needspace{12\baselineskip}` đặt trước câu |

**Đáp án chỉ có một nguồn:** `\True` và `\shortans`. Bảng đáp án cuối đề và phụ lục bản học sinh tự sinh từ đó, không gõ tay. Đáp án gốc bị sửa thì ghi `%[answer_from: …]` cạnh câu.

## 3. Cấm trong `parts/*.tex` (công cụ sẽ bắt)

| Loại | Không dùng | Dùng thay |
|---|---|---|
| Khoảng cách, căn lề | `\vspace`, `\medskip`, `\smallskip`, `\bigskip`, `\noindent`, `\centering`, `\raggedleft`, `\raggedright`, `\hfill`, `\setlength` | Bỏ hẳn, hoặc `\mdgiua` |
| Bảng thô | `tabular`, `tabularx`, `longtable`, `\hline`, `\makecell`, `\renewcommand{\arraystretch}` | `mdbang`, `mdbangrong`, `\mdo` |
| Cỡ chữ, màu | `\small`, `\footnotesize`, `\large`, `\textcolor`, `\color` | Bỏ hẳn |
| Ảnh thô | `\includegraphics` | `\mdhinh` |
| Gõ tay cấu trúc câu | `\textbf{Câu 1}`, `\textbf{A.}`, gạch chân đáp án, `\begin{loigiai}`, `\bangdapan{` | `ex`, `\choice`, `\True`, `\loigiai{}` |
| Khác | `~`, `\renewcommand\frac`, `\newpage`, `\pagebreak` | Dấu cách; `\Needspace` |
