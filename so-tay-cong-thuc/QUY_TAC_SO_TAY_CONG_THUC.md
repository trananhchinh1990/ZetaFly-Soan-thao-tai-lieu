# Quy tắc soạn sổ tay công thức: nội dung + giao diện + dòng lệnh (v1.0)

Rút ra từ toàn bộ quá trình làm *Sổ tay công thức Toán 11* (v1 → v36, tháng 12/2026).

**Phạm vi.** Chỉ dùng cho loại tài liệu "sổ tay công thức" khổ A5. Đề thi, chuyên đề, bài tập vẫn theo kĩ năng [`tai-lieu-hoc-tap`](../tai-lieu-hoc-tap/) (lớp `zetafly`, A4, 12pt).

**Mức độ.** Mặc định là quy tắc người dùng đã yêu cầu hoặc đã duyệt. Dòng có dấu **(TT)** là kinh nghiệm kĩ thuật rút ra khi làm, có thể bỏ.

**Từ dùng.** "Người dùng" là giáo viên giao việc. "AI" là bất kì công cụ AI nào đang soạn.

**Tệp đi kèm** (thư mục `mau/` và `cong-cu/`)

| Tệp | Vai trò |
|---|---|
| `sotay.sty` | Toàn bộ giao diện: màu, cỡ chữ, khoảng cách, lệnh |
| `mathdb.sty` | Gói nền của MathDB (phân số, vectơ, kiểu nét TikZ) |
| `main_mau.tex`, `noidung_mau.tex` | Mẫu biên dịch được, có đủ các thành phần |
| `bia.tex`, `thongtin.tex`, `biasau.tex` | Bìa trước, trang thông tin, bìa sau |
| `cong-cu/kiem_sotay.py` | Kiểm lỗi trước khi giao |

---

## A. NỘI DUNG

### A1. Giữ nguồn, xin duyệt
1. Giữ nội dung gốc. Không tự rút gọn, không tự thêm mục mới (ví dụ dòng "dùng khi nào").
2. Muốn sửa câu chữ: lập bảng 2 cột **Hiện tại | Đề xuất sửa**, chờ duyệt rồi mới sửa. Chỉ sửa đúng mục được duyệt.
3. Lỗi toán chắc chắn sai thì sửa và báo lại. Chỗ chưa chặt chẽ nhưng chưa chắc thì nêu ra để người dùng quyết, không tự sửa.
4. Không đảo thứ tự các khối nội dung để lấp chỗ trống. Bản v25 bị bỏ vì lí do này.

### A2. Cách viết
1. **Nhãn đi liền nội dung trên một dòng:** "Cách 1: Xét hiệu…", "Chú ý: …", "Điều kiện có nghiệm: …". Nhãn chỉ đứng riêng khi ngay sau nó là danh sách a), b), c) hoặc công thức căn giữa.
2. Không để câu dẫn cụt đứng một mình ("Khi đó:", "Ta có:"). Gộp vào câu trước.
3. Khối công thức chỉ chứa công thức. Lời giải thích dài ("trong đó…", "thay vào (*)…") đưa ra ngoài thành dòng chữ. Điều kiện ngắn được đứng cuối công thức.
4. Phân số trong dòng chữ viết a/b: n/4, π/2, m/n. Phân số tầng chỉ dùng trong khối công thức và bảng.
5. Không để dòng cuối đoạn chỉ còn 1–2 chữ.
6. Định nghĩa viết gọn thành một câu, ngay sau là bảng công thức. Mẫu: mục 2.2 Cấp số cộng, 2.3 Cấp số nhân.

### A3. Kí hiệu toán

| Nội dung | Viết đúng | Không viết |
|---|---|---|
| Phép nhân | `a\cdot b` hoặc viết liền `abc` | dấu chấm: `S.h`, `cos α.cos β` |
| Hàm số | `\sin x`, `\arctan m`, `\lg x` | `\text{sin}x` |
| Độ | gõ thẳng `30°` trong công thức | số 0 viết mũ |
| Dấu ba chấm | `+\cdots+` ; `1,\ 2,\ \ldots` | `...` |
| Điều kiện k | `\quad (k\in \mathbb{Z})`, ngoặc thường | mỗi chỗ một kiểu ngoặc |
| Điều kiện hai cơ số | `0<a\ne 1,\ 0<b\ne 1` | `0<a,\,b\ne 1` (mơ hồ) |
| Chữ trong công thức | `\quad\text{với } n\ge 2` | chèn `\,\,` để tạo khoảng trắng |
| Khoảng, đoạn | `(a;b)`, `[a;b]` | dấu phẩy |
| Tên hình | `S.ABCD`, `ABC.A'B'C'` | |

Chính tả thống nhất: **kì, thỏa, lũy, tùy, hóa, hòa, logarit**. **(TT)**: theo cách viết xuất hiện nhiều nhất trong nguồn Toán 11.

### A4. Đánh số
Số sinh tự động theo chủ đề: chủ đề 3 → mục 3.1 → tiểu mục 3.1.1. Không gõ số chủ đề bằng tay, không nhảy số, không để mục rỗng.

---

## B. GIAO DIỆN

### B1. Thông số cố định

| Hạng mục | Giá trị |
|---|---|
| Khổ, lề | A5, in hai mặt. Trên 11, dưới 10, trong 12, ngoài 9 mm |
| Chữ đọc | 10pt, giãn dòng khoảng 14,2pt, Times New Roman (máy không có thì Liberation Serif) |
| Công thức | Phông kiểu Times (`mathptmx`), cùng cỡ với chữ |
| Tiêu đề, nhãn | Fira Sans đậm: chủ đề 13,5pt (số 24pt), mục 12pt, tiểu mục và nhãn 10pt |
| Khoảng cách dòng công thức | **2 mức**: 6pt (một tầng), 9pt (có phân số, lim, hệ) |
| Ảnh | Tỉ lệ gốc 0,139; phóng tối đa 0,1807 (+30%) |
| Khối chữ – hình | Chữ 58%, hình 40% bề rộng |
| Nền công thức trọng tâm | Màu chủ đề 8% |
| Nền tiêu đề bảng | Màu chủ đề 14% |

Đã in thử và chốt **10pt**. Không tăng lên 11 hoặc 12pt.

### B2. Cỡ chữ
Mọi nội dung đọc dùng một cỡ 10pt, kể cả "Chú ý", "Nhận xét", dòng điều kiện. Chỉ hai nơi được nhỏ hơn: **chú thích hình** (8pt) và **chữ trong bảng** (9pt khi cần vừa bảng). Trong một bảng, mọi công thức cùng cỡ.

### B3. Màu
1. Mỗi chủ đề một màu (`c1`…`c10`), dùng cho: thanh chủ đề, ô số, tai trang, đầu trang, số trang, dấu đầu ý. Phần còn lại đen và xám.
2. Tiêu đề không gạch chân. Không dùng khung viền hay vạch trái quanh nội dung.
3. **Nền công thức:** mặc định không nền. AI lập danh sách đề xuất, người dùng chọn công thức nào có nền. Khi tô:
   - nền ôm sát công thức, không tràn hết dòng;
   - không tô công thức nằm trong dòng chữ;
   - các công thức cùng vai trò trong một nhóm phải được xử lí giống nhau.
4. Trang thông tin tác giả để nền trắng.

### B4. Căn thẳng hàng

| Loại khối | Căn theo |
|---|---|
| Công thức đơn | Giữa trang, đứng riêng một dòng |
| Chuỗi biến đổi, nhóm công thức cùng dạng (cộng, nhân đôi, hạ bậc) | Dấu "=" (hoặc ⇔) |
| Các công thức **độc lập** xếp 2–3 cột (giới hạn đặc biệt…) | **Đầu công thức**, thẳng lề trái |
| Bảng nhãn – công thức (công sai, số hạng tổng quát…) | **Đầu công thức**, thẳng lề trái |

Công thức ngắn cùng loại xếp 2 cột thay vì 1 cột. Đại lượng cặp đôi (Δx, Δy) phải cùng một hàng dọc.

### B5. Dấu đầu ý

| Cấp | Dấu |
|---|---|
| 1 | ▸ màu chủ đề |
| 2 | ○ rỗng, thụt thêm một cấp |
| Có nhãn | a), 1), TH1:, B1: đậm, màu chủ đề |

**Cấm gạch ngang đầu dòng** trước công thức: đọc nhầm thành dấu trừ.

### B6. Bảng
1. Giá trị dùng chung cho nhiều hàng (a > 0, L > 0) phải gộp ô bằng `\multirow`.
2. Phân số không chạm đường kẻ. Không dùng `\resizebox` để ép bảng.
3. **Bảng khảo sát, so sánh hai trường hợp:** tên hàng ở cột trái (đậm, màu chủ đề), chỉ có kẻ ngang mảnh, tiêu đề nền nhạt, mỗi ý một hàng. Mẫu: mục 4.4, 4.5.
4. **Bảng nhiều công thức:** hàng cao đều theo 3 mức 8,1 / 11 / 12,6 mm. Bảng dài thì giãn cho trọn một trang. Mẫu: mục 5.2.
5. Các bảng còn lại giữ kiểu kẻ lưới xám. Việc đổi hết sang kiểu ở điểm 3 **chưa được người dùng quyết định**: không tự đổi.

### B7. Hình
1. Hình đứng riêng: giữa trang; nhiều hình trên một hàng cách nhau 4 mm.
2. Hình cạnh chữ: chữ trái, hình phải, mọi hình thẳng một trục dọc.
3. Chú thích nằm ngay dưới hình và thẳng giữa hình.
4. Đồ thị hàm số vẽ lại bằng TikZ. Đối chiếu từng nhãn với hình gốc (ảnh tan cũ từng ghi π thay cho −π).
5. Phóng ảnh được, nhưng không được làm đổi chỗ nội dung giữa các trang.

### B8. Ngắt trang
1. Chủ đề 1 bắt đầu ở trang mới. Chủ đề khác chỉ sang trang mới khi trang còn **dưới nửa trang** (phương án P1).
2. Đề mục luôn đi kèm ít nhất vài dòng nội dung. Định nghĩa đi cùng công thức của nó, chữ đi cùng hình.
3. Tránh khoảng trống lớn cuối trang, nhưng không đổi thứ tự nội dung để lấp.
4. Không dùng `\newpage`, `\pagebreak` trong nội dung.

### B9. Bìa và in
1. Đủ **bìa trước + bìa sau** cùng bộ màu. Hình trên bìa đúng chương trình của lớp (Toán 11 không có dấu tích phân) và đại diện đủ các chủ đề.
2. Trang 2: tên sách, người biên soạn, liên hệ góp ý.
3. Nội dung bìa lệch 4,5 mm về phía xa gáy, bù phần gáy bị gấp.
4. Tổng số trang **chia hết cho 4**, bìa sau là trang cuối.
5. Bản in: A4 ngang, 2 trang một mặt, in hai mặt rồi gấp đôi.

---

## C. DÒNG LỆNH

### C1. Khung tệp
```latex
\documentclass[10pt]{article}
\usepackage{longtable,diagbox}
\usepackage{sotay}     % nạp TRƯỚC mathdb
\usepackage{mathdb}
\begin{document}
\input{bia}            % gọi luôn thongtin.tex và in mục lục
\input{tranhanh}       % trang Tra nhanh
\input{noidung}
\input{biasau}
\end{document}
```
Biên dịch **3 lần**: `xelatex -no-shell-escape main.tex`

### C2. Đề mục và nhãn

| Việc | Lệnh |
|---|---|
| Chủ đề | `\chuong[Nhóm]{Tên ngắn}{Tên đầy đủ}` |
| Mục 3.1 | `\muc{1}{Tên}` |
| Tiểu mục 3.1.2 | `\tieumuc{1.2}{Tên}` |
| Giữ đề mục cùng n dòng sau | `\muc[n]{…}{…}`, `\tieumuc[n]{…}{…}` (mặc định 6) |
| Nhóm có ô vuông ■ | `\nhan{Tên}` |
| Nhóm công thức có ô vuông ■ | `\begin{thect}{Tên} … \end{thect}` |
| Nhãn chạy liền | `\nhanl{Cách 1:} nội dung` |
| Chú ý, nhận xét | `\begin{luuy} \nhanluuy{Chú ý:} … \end{luuy}` |
| Mục trong trang Tra nhanh | `\label{tra:7}` tại chỗ, `\tra{tra:7}{c2}{Cấp số nhân}` |

### C3. Công thức
```latex
% thường: giữa trang, không nền
\begin{ct}
\(V=\dfrac{1}{3}S\cdot h\)
\end{ct}

% trọng tâm: có nền (chỉ công thức người dùng đã chọn)
\begin{ctn}\(P(AB)=P(A)P(B)\)\end{ctn}

% nhóm cùng dạng, thẳng dấu =
\(\begin{array}{r@{\;}l@{\qquad}r@{\;}l}
A&=B & C&=D\\[\stdongcao]
E&=F & G&=H
\end{array}\)

% công thức độc lập xếp cột, thẳng lề trái
\(\begin{array}{@{}l@{\qquad\qquad}l@{}}
A=B & C=D\\[\stdongthap]
E=F & G=H
\end{array}\)

% nhãn – công thức, thẳng đầu công thức (cột phải đã ở chế độ toán)
\begin{nhanct}
\ybul\textbf{Công sai:} & d=u_{n}-u_{n-1}\hangnhan
\ybul\textbf{Số hạng tổng quát:} & u_{n}=u_{1}+(n-1)d
\end{nhanct}
```
Khoảng cách dòng chỉ dùng `\stdongthap` (6pt) hoặc `\stdongcao` (9pt). Công thức quá dài: bọc `\vua{…}`.

### C4. Danh sách

| Cấp | Lệnh |
|---|---|
| 1 | `\y{…}` |
| 2 | `\yy{…}` |
| Có nhãn | `\yn{a)}{…}` |
| Hai ý ngắn cạnh nhau | `\caphai{…}{…}` |

### C5. Hình

| Việc | Lệnh |
|---|---|
| Một hình giữa trang | `\hinh{}{fig/A.png}` |
| Nhiều hình một hàng | `\hanghinh{\stanh{fig/A.png}\hspace{4mm}\stanh{fig/B.png}}` |
| Chữ trái, ảnh phải | `\hinhphai[chú thích]{}{fig/A.png}{chữ}` |
| Chữ trái, hình TikZ phải | `\trphai{chữ}{hình}` |
| Đổi tỉ lệ riêng một ảnh | trong `tile_anh.tex`: `\stanhtile{FIG021}{0.1668}` |

### C6. Bảng
```latex
% khảo sát, so sánh hai trường hợp
\begin{bangkhaosat}{\(a>1\)}{\(0<a<1\)}
\tenhang{Tập xác định} & \(\mathbb{R}\) & \(\mathbb{R}\)\\\hline
\ghichubang{Nhận xét chung ở hàng cuối.}
\end{bangkhaosat}

% bảng công thức: \hangcao đặt ở đầu MỌI ô trong hàng
\begin{bang}{|M{0.44\linewidth}|M{0.44\linewidth}|}\hline
\dau Hàm số theo \(x\) & Hàm hợp \(u=u(x)\)\\\hline
\hangcao{\hcphanso}\((\ln x)'=\frac{1}{x}\) & \hangcao{\hcphanso}\((\ln u)'=\frac{u'}{u}\)\\\hline
\end{bang}
```
Mức cao hàng: `\hcthuong`, `\hcphanso`, `\hclon`. Loại cột: `M{rộng}` giữa, `P{rộng}` trái, `C`/`L` tự giãn trong `tabularx`.

### C7. Đổi giao diện
Chỉ sửa trong `sotay.sty`, không sửa rải rác trong nội dung.

| Muốn đổi | Sửa |
|---|---|
| Màu chủ đề | `\definecolor{c1}`…`{c10}` |
| Độ đậm hoặc bỏ nền công thức | `\stnen` (`stch!8`; bỏ nền: `white`) |
| Khoảng cách dòng công thức | `\stdongthap`, `\stdongcao` |
| Cỡ ảnh chung | `\sttile` |
| Tỉ lệ cột chữ – hình | `\sttrai`, `\stphai` |
| Độ lệch nội dung bìa | `\bialech` (trong `bia.tex`) |

### C8. Không dùng
- `\resizebox`, `itemize`, `enumerate`, `\newpage`, `\pagebreak`, `\\[7pt]` và các số gõ tay khác.
- `ctc`, `ctw`, `\hai`, `\anh`, `meo`: lệnh cũ, còn trong tệp kiểu chỉ để bản Toán 11 biên dịch được. **(TT)**
- `\Needspace`, `\enlargethispage`: chỉ là miếng vá cuối cùng. Đặt sau khi nội dung đã chốt, vì đổi nội dung là phải vá lại. **(TT)**
- `\arrayrulecolor` trong nội dung: lệnh này có tác dụng toàn cục, màu kẻ sẽ lan sang mọi bảng phía sau. **(TT)**

---

## D. QUY TRÌNH

1. **Đề xuất → duyệt → làm.** Chỉ làm mục đã duyệt. Thay đổi giao diện lớn: gửi trang mẫu trước.
2. Ưu tiên cách sửa đơn giản, trực tiếp. Giải thích ngắn.
3. Soạn ở vai giáo viên, rồi đọc lại ở vai học sinh để phản biện: tìm có nhanh không, có nhất quán không, có chỗ nào dễ hiểu nhầm không.
4. Mỗi lần sửa tăng một số phiên bản và giữ bản trước để quay lại được.
5. **Kiểm trước khi giao:**
   - chạy `python3 -I cong-cu/kiem_sotay.py <thư mục nguồn>`: phải 0 lỗi, các dòng XEM thì nhìn lại;
   - so với bản trước xem trang nào đổi, **so cả hình ảnh trang chứ không chỉ chữ (TT)**;
   - xem bằng mắt mọi trang có đổi và các trang ngay sau nó;
   - giải nén gói nguồn và biên dịch lại.
6. **Giao đủ 3 tệp:** PDF A5 để đọc, PDF A4 để in gấp đôi, gói nguồn `.zip`.

```latex
% tệp in A4 gấp đôi
\documentclass{article}
\usepackage[a4paper,landscape]{geometry}
\usepackage{pdfpages}
\begin{document}
\includepdf[pages=-,booklet=true]{So_tay_A5.pdf}
\end{document}
```

---

## E. PHƯƠNG ÁN ĐÃ THỬ VÀ BỎ

| Phương án | Kết luận |
|---|---|
| Khung hoặc vạch màu quanh mọi công thức | Trang bị cắt vụn, rối mắt |
| AI tự phân loại công thức để tô nền | Tùy tiện. Nay người dùng chọn |
| Mỗi chủ đề một trang mới (P2) | Không ổn, dùng P1 |
| Chữ 11pt | In thử không đạt, giữ 10pt |
| Sắp xếp lại các khối cho kín trang (v25) | Bỏ |
| Thêm dòng "dùng khi nào" | Không dùng |
| Bộ đề xuất rút gọn nội dung ở v27 | Bỏ toàn bộ |
| Ba mức cỡ chữ, thang thụt lề ba bậc | Không dùng |
