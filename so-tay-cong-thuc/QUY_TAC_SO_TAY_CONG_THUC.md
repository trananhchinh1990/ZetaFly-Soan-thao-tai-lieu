# Quy tắc soạn sổ tay công thức: nội dung + giao diện + dòng lệnh (v2.1)

Rút ra từ quá trình làm *Sổ tay công thức Toán 11* (v1 → v36), *Toán 10* (v1 → v15) và *Toán 12*, tháng 12/2026.

**Phạm vi.** Chỉ dùng cho loại tài liệu "sổ tay công thức" khổ A5. Đề thi, chuyên đề, bài tập vẫn theo kĩ năng [`tai-lieu-hoc-tap`](../tai-lieu-hoc-tap/) (lớp `zetafly`, A4, 12pt).

**Mức độ.** Mặc định là quy tắc người dùng đã yêu cầu hoặc đã duyệt. Dòng có dấu **(TT)** là kinh nghiệm kĩ thuật rút ra khi làm, có thể bỏ.

**Từ dùng.** "Người dùng" là giáo viên giao việc. "AI" là bất kì công cụ AI nào đang soạn.

**Tệp đi kèm** (thư mục `mau/` và `cong-cu/`)

| Tệp | Vai trò |
|---|---|
| `sotay.sty` | Toàn bộ giao diện: màu, cỡ chữ, khoảng cách, lệnh |
| `mathdb.sty` | Gói nền của MathDB (phân số, vectơ, kiểu nét TikZ) |
| `main_mau.tex`, `noidung_mau.tex` | Mẫu biên dịch được, có đủ các thành phần |
| `bia.tex`, `thongtin.tex`, `biasau.tex` | Bìa trước, trang thông tin, bìa sau (lẻ trang thì tự thêm trang ghi chú) |
| `booklet.tex`, `ghichu.tex`, `ghichu_trang.tex` | Tệp in A4 gấp đôi và trang ghi chú |
| `cong-cu/kiem_sotay.py` | Kiểm lỗi trước khi giao |

---

## A. NỘI DUNG

### A1. Giữ nguồn, xin duyệt
1. Giữ nội dung gốc. Không tự rút gọn, không tự thêm mục mới (ví dụ dòng "dùng khi nào").
2. Muốn sửa câu chữ: lập bảng 2 cột **Hiện tại | Đề xuất sửa**, chờ duyệt rồi mới sửa. Chỉ sửa đúng mục được duyệt.
3. Lỗi toán chắc chắn sai thì sửa và báo lại. Chỗ chưa chặt chẽ nhưng chưa chắc thì nêu ra để người dùng quyết, không tự sửa. Cách rà: [`RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md).
4. Không đảo thứ tự các khối nội dung để lấp chỗ trống. Bản v25 bị bỏ vì lí do này.
5. Đề xuất người dùng đã bỏ qua thì ghi lại trong báo cáo và không đề xuất lại.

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
| Nền tiêu đề bảng | Bảng thẻ: màu chủ đề 70%, chữ trắng. Bảng kẻ thường: 14% |

Đã in thử và chốt **10pt**. Không tăng lên 11 hoặc 12pt.

### B2. Cỡ chữ
Mọi nội dung đọc dùng một cỡ 10pt, kể cả "Chú ý", "Nhận xét", dòng điều kiện. Chỉ hai nơi được nhỏ hơn: **chú thích hình** (8pt) và **chữ trong bảng** (9pt khi cần vừa bảng). Trong một bảng, mọi công thức cùng cỡ.

### B3. Màu
1. Mỗi chủ đề một màu (`c1`…`c11`), dùng cho: thanh chủ đề, ô số, tai trang, đầu trang, số trang, dấu đầu ý. Phần còn lại đen và xám.
2. Tiêu đề không gạch chân. Không dùng khung viền hay vạch trái quanh nội dung.
3. **Nền công thức:** mặc định không nền. AI lập danh sách đề xuất, người dùng chọn công thức nào có nền. Khi tô:
   - nền ôm sát công thức, không tràn hết dòng;
   - không tô công thức nằm trong dòng chữ;
   - các công thức cùng vai trò trong một nhóm phải được xử lí giống nhau.
4. Trang thông tin tác giả để nền trắng.
5. Đã duyệt tô nền ở Toán 10: dấu tam thức, Vi-ét, tổ hợp và Newton, côsin, sin và diện tích, tích vô hướng, khoảng cách và đường tròn, phương sai và xác suất.
6. Màu chỉ để phân cấp, không lan sang chữ thường. Màu nhạt vừa phải, không dùng màu đậm đặc trên mảng lớn.

### B4. Căn thẳng hàng

| Loại khối | Căn theo |
|---|---|
| Công thức đơn | Giữa trang, đứng riêng một dòng |
| Chuỗi biến đổi **một cột** | Dấu "=" (hoặc ⇔) |
| Mọi khối chia 2–3 cột, kể cả công thức cùng dạng | **Đầu công thức**, thẳng lề trái, các cột cùng một trục dọc |
| Bảng nhãn – công thức (công sai, số hạng tổng quát…) | **Đầu công thức**, thẳng lề trái |

Công thức ngắn cùng loại xếp 2 cột thay vì 1 cột. Đại lượng cặp đôi (Δx, Δy) phải cùng một hàng dọc.

- **Phép chia đa thức:** đặt tính, không đóng bảng. Hạng tử thẳng cột theo bậc, vạch đứng và gạch ngang dưới số chia, gạch dưới mỗi số trừ (`\stchiadt`).
- **Sơ đồ Hooc-ne:** mọi ô căn giữa; khối công thức hai cột đi kèm đặt **giữa trang**, không dồn về lề trái.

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
5. **Mọi bảng dữ liệu dùng kiểu thẻ bo góc** (môi trường `stthe`), thay cho kiểu ở điểm 3 và kiểu lưới xám:
   - bo góc rất nhẹ (0,8 mm), viền 0,4 pt (màu chủ đề 45%), tiêu đề nền màu chủ đề 70% chữ trắng, cột nhãn nền nhạt, kẻ trong mảnh;
   - chữ tiêu đề và cột nhãn **không in đậm**, cả chữ lẫn kí hiệu toán; tiêu đề ghi tên loại nội dung ("Định lí"), không có dấu hai chấm;
   - độ rộng từng cột đặt theo nội dung. Lưới hình và tam giác Pascal không đóng thẻ.
6. Có **đường kẻ dọc nhạt** giữa các cột.
7. **Bảng và khối công thức được ngắt hàng sang trang kế** để lấp chỗ trống, lặp lại hàng tiêu đề. Bảng ngắn cần giữ nguyên: đặt giữa `\stnguyen` và `\stroi`.
8. **Bảng xét dấu không dùng môi trường bảng thường:** kẻ dọc chia cột làm −∞, nghiệm thành các "ô", sai logic toán. Vẽ bằng TikZ (`\stxetdau`): chỉ một đường dọc sau cột nhãn; không kẻ giữa −∞, +∞ và các khoảng; tại mỗi nghiệm là một vạch mảnh đi qua số 0 ở hàng f(x). Điểm 6 không áp dụng cho loại bảng này. Hàng cao 5,2 mm (tiêu đề có phân số 7,8 mm), rộng 100 mm.
9. **Thông số bảng thẻ:** **(TT)**
   - Bảng ngắn không kéo giãn hết dòng: bề rộng bằng tổng các cột (mm), bảng nằm giữa trang; các bảng cùng loại đứng gần nhau dùng chung bề rộng.
   - Ô: đệm trên = dưới = 1,3 mm, đệm ngang 6 pt, hàng thấp nhất 6,4 mm, chữ căn giữa theo chiều dọc; chữ ở cột nhãn dùng màu chủ đề.
   - Khi bảng sang trang: không để lẻ một hàng đầu hoặc một hàng cuối; bảng gộp cột chỉ tách trước hàng tiêu đề phụ (a > 0, a < 0).
10. **Dấu ngoặc nhọn thẳng hàng:** các hệ điều kiện nằm ở nhiều hàng của cùng một cột phải thẳng mép trái dấu ngoặc, không căn giữa riêng từng ô. Lệnh: `\thang`, `\stdo` (C6).

### B7. Hình
1. Hình đứng riêng: giữa trang; nhiều hình trên một hàng cách nhau 4 mm.
2. Hình cạnh chữ: chữ trái, hình phải, mọi hình thẳng một trục dọc.
3. Chú thích nằm ngay dưới hình và thẳng giữa hình.
4. Đồ thị hàm số vẽ lại bằng TikZ. Đối chiếu từng nhãn với hình gốc (ảnh tan cũ từng ghi π thay cho −π).
5. Phóng ảnh được, nhưng không được làm đổi chỗ nội dung giữa các trang.
6. **Hình hình học phẳng** theo mục G22 của `QUY_TAC_VE_HINH.md` trong repo [ZetaFlyer-Mathtools](https://github.com/trananhchinh1990/ZetaFlyer-Mathtools); lệnh vẽ: `mau/hinh_tai_lieu.sty` ở repo đó. Tóm tắt:
   - Chép hình dạng, tỉ lệ từ SGK và ghi nguồn; hình tự vẽ phải báo để duyệt.
   - Hình chỉ chứa yếu tố của ý đang nói; đủ kí hiệu của khái niệm (cung góc, dấu vuông, vạch bằng nhau).
   - Cỡ kí hiệu: dấu vuông 1,4 mm (hình lớn 2 mm), cung góc 2,4–4 mm, vạch bằng nhau dài 1,7 mm.
   - Hình cùng hàng căn theo mốc (đáy đa giác, tâm đường tròn), chú thích trên một dòng.
7. **Hình phải khớp công thức cạnh nó.** Tính thử trên hình: chiều vectơ theo tọa độ, bên nào của đường thẳng, thứ tự điểm.
8. **Đường tiệm cận tô màu riêng** (Toán 12): đỏ `C62828`, nét 0,8 pt, nhãn phương trình cùng màu; đồ thị và trục giữ màu đen. `sotay.sty` có sẵn màu tên `tcan`.

### B8. Ngắt trang
0. **Logic dàn trang:** dàn nội dung sao cho chân trang ít khoảng trống nhất, không quan tâm ra bao nhiêu trang; kéo văn bản từ trang sau lên trang trước. Dàn xong mới đếm trang. Không giãn hay co nội dung để đạt số trang.
1. Chủ đề 1 bắt đầu ở trang mới. Chủ đề khác chạy tiếp ngay sau chủ đề trước, miễn là thanh chủ đề còn đi kèm được mục đầu tiên và vài dòng nội dung.
2. Đề mục luôn đi kèm ít nhất vài dòng nội dung. Định nghĩa đi cùng công thức của nó, chữ đi cùng hình.
3. Tránh khoảng trống lớn cuối trang, nhưng không đổi thứ tự nội dung để lấp. Được: cho bảng dài ngắt trang (lặp hàng tiêu đề), đặt bảng cạnh chữ, hạ ngưỡng sang trang của chủ đề (`\stconcho`; đang dùng 0,24: trang còn dưới 24% mới sang trang).
4. Không dùng `\newpage`, `\pagebreak` trong nội dung.

### B9. Bìa và in
1. Đủ **bìa trước + bìa sau** cùng bộ màu. Hình trên bìa đúng chương trình của lớp (Toán 11 không có dấu tích phân) và đại diện đủ các chủ đề.
2. Trang 2: tên sách, người biên soạn, liên hệ góp ý.
3. Nội dung bìa lệch 4,5 mm về phía xa gáy, bù phần gáy bị gấp.
4. Bìa sau là trang cuối. PDF A5 chỉ cần **số trang chẵn**: nếu lẻ thì thêm 1 trang "Ghi chú" ngay trước bìa sau (tự động trong `biasau.tex`).
5. Bản in: A4 ngang, 2 trang một mặt, in hai mặt rồi gấp đôi. Riêng tệp này cần **bội của 4**; phần thiếu bù bằng trang ghi chú ngay trước bìa sau, chỉ trong tệp đó (`booklet.tex` tự làm).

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
| Giữ đề mục cùng n dòng sau | `\muc[n]{…}{…}`, `\tieumuc[n]{…}{…}` (mặc định 3, đổi ở `\stdongmuc`) |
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

% chuỗi biến đổi một cột, thẳng dấu =
\(\begin{array}{r@{\;}l}
A&=B\\[\stdongcao]
&=C
\end{array}\)

% chia 2, 3 cột, thẳng đầu công thức, ngắt trang được giữa các hàng
\hangcot{A=B}{C=D}
\stcach{thap}            % hoặc \stcach{cao}
\hangcot{E=F}{G=H}
\hangba{A}{B}{C}

% chia cột, cả khối nằm giữa trang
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
| Hình TikZ trong `fig/FIG001.tex` | `\stve{FIG001}`; chữ trái, hình phải: `\hinhphaive{FIG001}{chữ}` |
| Đổi tỉ lệ riêng một ảnh | trong `tile_anh.tex`: `\stanhtile{FIG021}{0.1668}` |

### C6. Bảng
```latex
% bảng thẻ (mặc định): \stO{rộng}{h tiêu đề | l nhãn | n thường}{c giữa | l trái}{s = có đệm dòng}{nội dung}
\begin{stthe}[3mm]{100.00mm}{%                     [đệm ngang]{tổng rộng các cột}{hàng tiêu đề}
\stR{\stO{44.00mm}{h}{c}{s}{Vị trí nghiệm}\stO{56.00mm}{h}{c}{s}{Điều kiện}}}
\stR{\stO{44.00mm}{n}{c}{s}{\(x_{1}<\alpha<x_{2}\)}\stO{56.00mm}{n}{c}{s}{\(a\cdot f(\alpha)<0\)}}
\stK                                               % kẻ ngang giữa hai hàng
\stR{…}
\end{stthe}

% bảng xét dấu: {hoành độ mm/nghiệm}{hoành độ mm/chữ trong khoảng}; bảng rộng 100 mm, cột nhãn 11 mm
\stxetdau{40/{\(x_{1}\)},71/{\(x_{2}\)}}{25.5/{cùng dấu \(a\)},55.5/{trái dấu \(a\)},86/{cùng dấu \(a\)}}
\stxetdau[7.8]{55.5/{$-\frac{b}{a}$}}{33/{trái dấu với \(a\)},78/{cùng dấu với \(a\)}}   % nghiệm là phân số
{\renewcommand{\stnhanxd}{y'}\stxetdau{…}{…}}      % đổi nhãn hàng hai cho một bảng (mặc định f(x))

% dấu ngoặc nhọn thẳng hàng: \stdo đo từng hệ của cột, \thang đặt hệ của hàng này vào hộp rộng bằng hệ rộng nhất
\newcommand{\heA}{\(\begin{cases}…\end{cases}\)}\newcommand{\heB}{\(\begin{cases}…\end{cases}\)}
\thang{\stdo{\heA}\stdo{\heB}}{\heA}               % ô hàng 1
\thang{\stdo{\heA}\stdo{\heB}}{\heB}               % ô hàng 2

% đường tiệm cận trong TikZ
\draw[tcan,line width=0.8pt,dashed] (1,-3)--(1,3) node[tcan,right] {\(x=1\)};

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
| Màu chủ đề | `\definecolor{c1}`…`{c11}` |
| Chữ "Chủ đề" / "Chương" ở đầu trang | `\stgoi` |
| Ngưỡng sang trang của chủ đề; số dòng đi kèm đề mục | `\stconcho`; `\stdongmuc` |
| Độ đậm hoặc bỏ nền công thức | `\stnen` (`stch!8`; bỏ nền: `white`) |
| Khoảng cách dòng công thức | `\stdongthap`, `\stdongcao` |
| Cỡ ảnh chung | `\sttile` |
| Tỉ lệ cột chữ – hình | `\sttrai`, `\stphai` |
| Màu đường tiệm cận | `\definecolor{tcan}` |
| Nhãn hàng hai của bảng xét dấu | `\stnhanxd` |
| Độ lệch nội dung bìa | `\bialech` (trong `bia.tex`) |

### C8. Không dùng
- `\resizebox`, `itemize`, `enumerate`, `\newpage`, `\pagebreak`, `\\[7pt]` và các số gõ tay khác.
- `ctc`, `ctw`, `\hai`, `\anh`, `meo`: lệnh cũ, còn trong tệp kiểu chỉ để bản Toán 11 biên dịch được. **(TT)**
- `\Needspace`, `\enlargethispage`: chỉ là miếng vá cuối cùng. Đặt sau khi nội dung đã chốt, vì đổi nội dung là phải vá lại. **(TT)**
- `\arrayrulecolor` trong nội dung: lệnh này có tác dụng toàn cục, màu kẻ sẽ lan sang mọi bảng phía sau. **(TT)**

### C9. Bẫy kĩ thuật đã gặp **(TT)**
- Đặt nội dung vào hộp (`\setbox`, `\vbox`) mà có `\color`: bọc `\color@begingroup … \color@endgroup`, nếu không màu lan ra chữ cả trang.
- TikZ `node` có `fill=white`: đặt màu chữ bằng `text=…`; viết tên màu trần sẽ ghi đè màu nền, ô thành đen.
- Chèn hình TikZ hoặc hộp giữa trang làm tăng khoảng cách đoạn và xô các trang sau: bọc trong nhóm có `\parskip0pt\nointerlineskip`.
- `\numexpr` chia có **làm tròn**; cần chia lấy phần nguyên thì dùng `\divide`.
- `\enlargethispage` có thể đẩy chữ chạm số trang: xem lại chân trang sau khi dùng.
- **Mục lục lệch một trang:** sau `\addcontentsline` có chỗ ngắt trang hợp lệ, đề mục sang trang sau còn số trang ghi trang trước. Phải có `\nobreak` ngay sau nó (`\muc` của `sotay.sty` v4.1 đã có). `kiem_sotay.py` so số trang trong mục lục với trang thật.
- **Bảng `longtable` sang trang mà mất hàng tiêu đề:** bảng vừa khít trang bị bộ ngắt trang thường cắt lại, không lặp tiêu đề. Cách chữa: kết thúc hàng cuối bằng `\\ \noalign{\nobreak\kern0pt}` trước `\end{longtable}`; nếu vẫn bị thì tăng mức phạt ngắt trang ở `\hline` (`\LT@@hline`, sửa trong `\AtBeginDocument` vì `colortbl` định nghĩa lại lệnh này). Xem bằng mắt đầu mọi trang có bảng nối tiếp.
- **Giảm `\arraystretch` của bảng làm bẹp hệ điều kiện trong ô:** `array`, `cases` bên trong thừa hưởng giá trị đó. Đặt lại `\renewcommand{\arraystretch}{1.05}` ngay trong ô.

---

## D. QUY TRÌNH

1. **Đề xuất → duyệt → làm.** Chỉ làm mục đã duyệt. Thay đổi giao diện lớn: gửi trang mẫu trước.
2. Ưu tiên cách sửa đơn giản, trực tiếp. Giải thích ngắn.
3. Soạn ở vai giáo viên, rồi đọc lại ở vai học sinh để phản biện: tìm có nhanh không, có nhất quán không, có chỗ nào dễ hiểu nhầm không.
4. Mỗi lần sửa tăng một số phiên bản và giữ bản trước để quay lại được.
5. **Kiểm trước khi giao:**
   - chạy `python3 -I cong-cu/kiem_sotay.py <thư mục nguồn>`: phải 0 lỗi (gồm số trang trong mục lục), các dòng XEM thì nhìn lại;
   - so với bản trước xem trang nào đổi, **so cả hình ảnh trang chứ không chỉ chữ (TT)**;
   - xem bằng mắt mọi trang có đổi và các trang ngay sau nó;
   - giải nén gói nguồn và biên dịch lại.
   - Sau mỗi lần sửa nội dung, xem lại danh sách "chân trang trống" và "đề mục nằm cuối trang" của công cụ: sửa một chỗ có thể làm hở chỗ khác.
6. **Vẽ lại hình của nguồn:** đề xuất hình nào giữ, hình nào vẽ lại; làm một PDF đặt **hình gốc | hình vẽ lại** cạnh nhau, ghi rõ chỗ gốc sai; được duyệt mới đưa vào sổ.
7. **Rà toán cả sổ** ít nhất một lần trước bản cuối, theo [`RA_SOAT_TOAN.md`](../RA_SOAT_TOAN.md).
8. **Giao đủ 3 tệp:** PDF A5 để đọc, PDF A4 để in gấp đôi, gói nguồn `.zip`.

Tệp in A4 gấp đôi: biên dịch `main.tex` và `ghichu_trang.tex` trước, rồi `booklet.tex` (tự chèn trang ghi chú cho đủ bội của 4).

---

## E. PHƯƠNG ÁN ĐÃ THỬ VÀ BỎ

| Phương án | Kết luận |
|---|---|
| Khung hoặc vạch màu quanh mọi công thức | Trang bị cắt vụn, rối mắt |
| AI tự phân loại công thức để tô nền | Tùy tiện. Nay người dùng chọn |
| Mỗi chủ đề một trang mới | Không ổn, để chủ đề chạy tiếp |
| Chữ 11pt | In thử không đạt, giữ 10pt |
| Sắp xếp lại các khối cho kín trang (v25) | Bỏ |
| Thêm dòng "dùng khi nào" | Không dùng |
| Bộ đề xuất rút gọn nội dung ở v27 | Bỏ toàn bộ |
| Ba mức cỡ chữ, thang thụt lề ba bậc | Không dùng |
| Giãn hoặc co nội dung để tổng số trang chia hết cho 4 | Bỏ. Dàn cho kín chân trang trước, đếm trang sau |
| Bảng xét dấu bằng bảng thường có kẻ dọc | Sai logic toán, thay bằng `\stxetdau` |
| Bảng kẻ lưới xám, dải màu xen kẽ, cột nhãn hai gạch đậm | Người dùng chọn thẻ bo góc |
| Bảng thẻ bo góc lớn, viền dày, màu đậm đặc, tiêu đề in đậm | Bo rất nhẹ, viền mảnh, màu nhạt đi, không in đậm |
| Khối 2 cột căn theo dấu "=" | Căn đầu công thức |
