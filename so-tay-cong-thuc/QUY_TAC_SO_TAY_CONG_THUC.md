# Quy tắc soạn sổ tay công thức (v2.5)

Rút ra từ Sổ tay công thức Toán 10, 11, 12 (tháng 12/2026). Đây là quy tắc người dùng đã yêu cầu hoặc đã duyệt. Mã viết đúng của từng thành phần: `mau/noidung.tex`. Thông số bằng số, bìa, bẫy kĩ thuật, phương án đã bỏ: `THAM_KHAO.md`.

## A. NỘI DUNG

### A1. Giữ nguồn, xin duyệt
1. Không tự rút gọn, không tự thêm mục mới (ví dụ dòng "dùng khi nào").
2. Muốn sửa câu chữ: lập bảng 2 cột **Hiện tại | Đề xuất sửa**, chờ duyệt, chỉ sửa đúng mục được duyệt.
3. Không đảo thứ tự các khối nội dung để lấp chỗ trống.
4. Đề xuất người dùng đã bỏ qua thì ghi lại trong báo cáo và không đề xuất lại.

### A2. Cách viết
1. **Nhãn đi liền nội dung trên một dòng:** "Cách 1: Xét hiệu…", "Chú ý: …". Nhãn chỉ đứng riêng khi ngay sau nó là danh sách a), b), c) hoặc công thức căn giữa.
2. Không để câu dẫn cụt đứng một mình ("Khi đó:", "Ta có:"). Gộp vào câu trước.
3. Khối công thức chỉ chứa công thức. Lời giải thích dài ("trong đó…") đưa ra ngoài thành dòng chữ. Điều kiện ngắn được đứng cuối công thức.
4. Phân số trong dòng chữ viết a/b: n/4, π/2. Phân số tầng chỉ dùng trong khối công thức và bảng.
5. Không để dòng cuối đoạn chỉ còn 1–2 chữ.
6. Định nghĩa viết gọn thành một câu, ngay sau là bảng công thức.
7. Số mục sinh tự động theo chủ đề: 3 → 3.1 → 3.1.1. Không gõ số chủ đề bằng tay, không nhảy số, không để mục rỗng.
8. Mỗi ý nói một lần: điều kiện đặt ở tên mục hoặc câu dẫn; hình đã cho thấy thì không chú thích lại.
9. Ghi chú viết thành lời toán ("với Δ = b² − 4ac"), không dùng dấu trang trí dễ nhầm với kí hiệu (như "!").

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

Chính tả thống nhất: **kì, thỏa, lũy, tùy, hóa, hòa, logarit**.

## B. TRÌNH BÀY

### B1. Chữ, màu, nền
1. Mọi nội dung đọc dùng một cỡ 10pt, kể cả "Chú ý", điều kiện. Không đổi cỡ chữ trong nội dung.
2. Màu do lệnh tự đặt theo chủ đề, không lan sang chữ thường. Tiêu đề không gạch chân. Chỉ đóng khung thứ cần nhìn thành một khối: định nghĩa, thẻ so sánh, bảng, sơ đồ; không dùng vạch trái.
3. **Nền công thức:** mặc định không nền (`ct`). AI lập danh sách đề xuất, người dùng chọn công thức nào có nền (`ctn`). Không tô công thức nằm trong dòng chữ. Các công thức cùng vai trò trong một nhóm xử lí giống nhau.

### B2. Căn thẳng hàng

| Loại khối | Căn theo |
|---|---|
| Công thức đơn | Giữa trang, đứng riêng một dòng |
| Chuỗi biến đổi **một cột** | Dấu "=" (hoặc ⇔) |
| Mọi khối chia 2–3 cột | **Đầu công thức**, thẳng lề trái, các cột cùng một trục dọc |
| Bảng nhãn – công thức | **Đầu công thức**, thẳng lề trái |
| Phép chia đa thức | Đặt tính, thẳng cột theo bậc (`\stchiadt`), không đóng bảng |
| Sơ đồ Hooc-ne | Mọi ô căn giữa; khối công thức đi kèm đặt giữa trang |

Công thức ngắn cùng loại xếp 2 cột thay vì 1 cột. Đại lượng cặp đôi (Δx, Δy) cùng một hàng dọc.

### B3. Dấu đầu ý
Cấp 1: ▸ (`\y`). Cấp 2: ○ (`\yy`). Có nhãn a), 1), TH1:, B1: (`\yn`). **Cấm gạch ngang đầu dòng:** đọc nhầm thành dấu trừ.

### B4. Bảng

| Bảng | Dùng |
|---|---|
| Mọi bảng dữ liệu, bảng công thức, bảng so sánh | `stthe` (thẻ bo góc) |
| Bảng xét dấu | `\stxetdau`; **cấm** bảng thường, vì kẻ dọc biến −∞ và nghiệm thành ô, sai logic toán |
| Lưới hình, tam giác Pascal | Không đóng thẻ |
| `bangkhaosat`, `bang` | Kiểu cũ, chỉ giữ khi sửa sổ đã có |

1. Chữ tiêu đề và cột nhãn **không in đậm**. Tiêu đề ghi tên loại nội dung ("Định lí"), không có dấu hai chấm.
2. Rộng từng cột đặt theo nội dung; tổng rộng các cột = số mm khai ở `stthe`, tối đa 126 mm. Bảng cùng loại đứng gần nhau dùng chung bề rộng.
3. Giá trị dùng chung cho nhiều hàng thì gộp. Phân số không chạm đường kẻ. Trong một bảng, mọi công thức cùng cỡ.
4. Các hệ `cases` nằm ở nhiều hàng của cùng một cột: thẳng mép trái dấu ngoặc bằng `\thang`, `\stdo`.
5. Bảng tự ngắt sang trang kế và lặp lại tiêu đề. Không để lẻ một hàng đầu hoặc một hàng cuối. Giữ bằng luật chung ở B6, không ép từng bảng.

### B5. Hình
1. Hình đứng riêng: giữa trang; nhiều hình một hàng cách nhau 4 mm. Hình cạnh chữ: chữ trái, hình phải.
2. Chú thích ngay dưới hình, thẳng giữa hình.
3. Đồ thị vẽ lại bằng TikZ, đối chiếu từng nhãn với hình gốc. **Hình phải khớp công thức cạnh nó:** tính thử chiều vectơ, bên nào của đường thẳng, thứ tự điểm.
4. Hình phẳng: chép hình dạng, tỉ lệ từ SGK và ghi nguồn; hình tự vẽ phải báo để duyệt. Chỉ vẽ yếu tố của ý đang nói, đủ kí hiệu (cung góc, dấu vuông 1,4 mm, vạch bằng nhau 1,7 mm). Hình cùng hàng căn theo mốc (đáy, tâm).
5. Đường tiệm cận: màu `tcan`, nét 0,8 pt, nhãn cùng màu; đồ thị và trục màu đen.
6. Muốn gọn thì thu nhỏ hình, giữ nguyên cỡ nhãn.

### B6. Ngắt trang
1. **Dàn cho chân trang ít khoảng trống nhất, không quan tâm ra bao nhiêu trang:** kéo văn bản từ trang sau lên trang trước. Xong mới đếm trang. Không giãn hay co nội dung để đạt số trang.
2. Chủ đề 1 bắt đầu ở trang mới, chủ đề khác chạy tiếp ngay sau.
3. Đề mục đi kèm ít nhất vài dòng nội dung; định nghĩa đi cùng công thức, chữ đi cùng hình.
4. Lấp chỗ trống bằng cách cho bảng dài ngắt trang, đặt bảng cạnh chữ. Không đổi thứ tự nội dung.

**Luật chung, không chỉnh cục bộ.** Gặp lỗi dàn trang thì tìm quy tắc và tham số đúng cho mọi trường hợp, rồi dựng lại cả sổ. Không sửa riêng từng hình, từng trang.

| Đối tượng | Luật | Giá trị đã thử (A5, 10pt) |
|---|---|---|
| Hình TikZ | Một tỉ lệ chung cho mọi hình, để cỡ chữ trong hình đều nhau | 93% |
| Hình trong ô bảng | Một khung chung: vừa bề rộng ô, có trần rộng và cao | 22 × 18 mm |
| Hình lớn đứng riêng | Một trần chiều cao chung | 0,45 chiều cao trang chữ |
| Ảnh chèn một hàng | Một chiều cao chung | 28 mm |
| Bảng | Được ngắt trang; cấm ngắt sau hàng đầu và trước hàng cuối (`\penalty10000` ở đường kẻ đó) | mỗi phần ≥ 2 hàng |
| Tiêu đề nhỏ (`\nhan`, `\nhanl`) | Kéo theo một số dòng chung | 4 dòng |
| Câu dẫn kết thúc bằng dấu hai chấm | Không ngắt trang ngay sau (`\nobreak`, do công cụ sinh mã chèn) | |

- Chọn giá trị: dựng vài bộ tham số, đo số trang và số trang hở trên 10%, rồi xem bằng mắt. Thêm bớt nội dung thì đo lại, vì đổi nhẹ tỉ lệ có thể lệch 2 trang.
- Luật chung chưa giữ được **đề mục đứng trước bảng hoặc hình không cắt được**: bảng thẻ và hình vẫn nhảy sang trang sau dù đã cấm ngắt. Phải soát riêng lỗi này và báo người dùng các trang còn mắc.
- Các luật trên chưa có sẵn trong `mau/` và `kiem_sotay.py`; dự án nào dùng thì khai trong tệp của dự án.

### B7. Phương pháp và công thức trình bày bằng sơ đồ
Mục tiêu: học sinh nhìn vào biết phải làm gì, theo thứ tự nào; sơ đồ và hình thay cho lời giảng. Ít chữ, nhiều hình.

**Khung của một mục phương pháp:** Bài toán (hoặc Định lí) → sơ đồ các bước → hình ở đúng bước → Chú ý.
1. Bài toán nêu ở dạng tổng quát (`ax+by≥c`), không dùng số cụ thể. Định lí ghi đủ giả thiết rồi mới đến kết luận.
2. Mỗi bước là một hành động ngắn. Các bước đánh số, nối bằng một đường mảnh; mũi tên dành cho sơ đồ cây, rẽ nhánh.
3. Hình đặt ngay tại bước nó minh họa (cạnh hoặc dưới), không dồn thành một hàng riêng ở cuối. Hình tổng quát, có trục Oxy, thu gọn vừa phải cho hài hòa với sơ đồ.
4. Chú ý: gom các trường hợp làm tương tự và ngoại lệ, không nhắc lại cách làm.

**Chọn hình thức theo loại nội dung**

| Nội dung | Cách trình bày |
|---|---|
| Quy trình giải | Các bước đánh số |
| Đúng/sai, hai trường hợp | Sơ đồ rẽ nhánh "Nếu … thì …" |
| Nhiều kết quả đi cùng nhau (S, P) | Ngoặc nhọn, mỗi đại lượng một hàng |
| So sánh nhiều trường hợp | Bảng; công thức định nghĩa (`Δ=b²−4ac`) ghi thẳng ở tiêu đề cột, không viết "theo Δ" |
| Một kiến thức có nhiều ứng dụng | Sơ đồ tư duy: gốc → các nhánh, mỗi nhánh một ô có tên |

**Phân cấp và so sánh**
1. Phân cấp bằng vị trí: các bước lùi vào so với đề mục. Trang trí nhạt hơn nội dung. Không lồng khung trong khung.
2. Hai trường hợp (a>0, a<0) đặt cạnh nhau. Bảng xét dấu, bảng biến thiên căn giữa, có viền.

**Hình và sơ đồ**
1. Các đường khác nhau tô màu khác nhau, không chỉ phân biệt bằng nét liền và nét đứt.
2. Sơ đồ sang trang: cuối trang ghi "còn tiếp ở trang sau", đầu trang sau lặp tên gốc kèm "(tiếp)", không cắt đôi một nhánh.
3. Dùng hình gợi liên tưởng: đồng xu; chấm đen là phần tử được chọn, chấm rỗng là không được chọn; mũi tên chỉ cách sắp xếp; dãy lược bớt phần tử ghi "⋯".
4. Bỏ chữ lặp lại điều hình đã thể hiện; nét vẽ không đè lên chữ, ký hiệu.
5. Sổ tay nguồn đã trình bày tốt thì dùng lại, không vẽ mới.

**Phủ chương trình:** sổ tay theo chương trình học phải có đủ kiến thức nêu trong yêu cầu cần đạt của Chương trình 2018.

Hộp của sơ đồ được có viền mảnh, nền nhạt; chữ trong hộp cùng cỡ với nội dung. Vẽ bằng TikZ trong `fig/FIGxxx.tex`, chèn bằng `\stve`.
Bỏ bớt ví dụ, bảng, hộp đang có vẫn phải xin duyệt (A1).

**Tự kiểm:** che phần chữ đi, nhìn sơ đồ và hình vẫn hiểu cách làm; hình đúng bước và đúng toán; công thức đủ giả thiết; mục nên gọn trong một trang.

## C. BẢNG LỆNH

Mã đầy đủ của các lệnh có dấu ✓ nằm trong `mau/noidung.tex`: chép rồi thay nội dung.

| Việc | Lệnh |
|---|---|
| Chủ đề ✓ | `\chuong[Nhóm]{Tên ngắn}{Tên đầy đủ}` |
| Mục 3.1; tiểu mục 3.1.2 ✓ | `\muc{1}{Tên}`; `\tieumuc{1.2}{Tên}` (không gõ số chủ đề) |
| Nhóm có ô vuông ■ ✓ | `\nhan{Tên}`; nhóm công thức: `\begin{thect}{Tên} … \end{thect}` |
| Nhãn chạy liền ✓ | `\nhanl{Cách 1:} nội dung` |
| Chú ý, nhận xét ✓ | `\begin{luuy} \nhanluuy{Chú ý:} … \end{luuy}` |
| Công thức thường; có nền ✓ | `\begin{ct}\(…\)\end{ct}`; `\begin{ctn}\(…\)\end{ctn}` |
| Chuỗi biến đổi một cột ✓ | `array` với `{r@{\;}l}`, trong `ct` |
| Chia 2, 3 cột ✓ | `\hangcot{A=B}{C=D}`; `\hangba{A}{B}{C}`; giữa hai hàng: `\stcach{thap}` hoặc `\stcach{cao}` |
| Nhãn – công thức ✓ | `\begin{nhanct} \ybul\textbf{Nhãn:} & công thức\hangnhan … \end{nhanct}` |
| Khoảng cách dòng công thức | `\\[\stdongthap]` (một tầng), `\\[\stdongcao]` (có phân số, lim, hệ) |
| Công thức quá dài | `\vua{…}` |
| Ý cấp 1, cấp 2, có nhãn ✓ | `\y{…}`, `\yy{…}`, `\yn{a)}{…}`; hai ý ngắn cạnh nhau: `\caphai{…}{…}` |
| Bảng thẻ ✓ | `stthe`, hàng `\stR{…}`, ô `\stO{rộng}{h tiêu đề \| l nhãn \| n thường}{c \| l}{s}{nội dung}`, kẻ ngang `\stK` |
| Bảng xét dấu ✓ | `\stxetdau{mm/nghiệm,…}{mm/dấu,…}`: rộng 100 mm, cột nhãn 11 mm |
| Dấu ngoặc nhọn thẳng hàng ✓ | `\thang{\stdo{\heA}\stdo{\heB}}{\heA}` |
| Phép chia đa thức ✓ | `\stchiadt{…}` |
| Ảnh giữa trang; nhiều ảnh | `\hinh{}{fig/A.png}`; `\hanghinh{\stanh{fig/A.png}\hspace{4mm}\stanh{fig/B.png}}` |
| Nhiều hình TikZ một hàng, thẳng mốc | `\hanghinh{\hc{hình}{chú thích}\hspace{8mm}\hc{hình}{chú thích}}` |
| Chữ trái, ảnh phải | `\hinhphai[chú thích]{}{fig/A.png}{chữ}` |
| Chữ trái, hình TikZ phải ✓ | `\trphai{chữ}{hình}`; hình ở `fig/FIG001.tex`: `\hinhphaive{FIG001}{chữ}`, `\stve{FIG001}` |
| Trang Tra nhanh (tùy chọn) | tạo `tranhanh.tex`, bỏ dấu `%` trong `main.tex`; `\label{tra:7}` tại chỗ, `\tra{tra:7}{c2}{Cấp số nhân}` |

**Không dùng:** `\resizebox`, `itemize`, `enumerate`, `\newpage`, `\pagebreak`, `\\[7pt]` và số gõ tay khác, `\vspace`, `\arrayrulecolor`, `ctc`, `ctw`, `\hai`, `\anh`, `meo`. `\Needspace`, `\enlargethispage` chỉ là miếng vá cuối cùng, đặt sau khi nội dung đã chốt.

## D. QUY TRÌNH
1. Thay đổi giao diện lớn: gửi trang mẫu trước.
2. Soạn ở vai giáo viên, rồi đọc lại ở vai học sinh: tìm có nhanh không, có nhất quán không, có chỗ nào dễ hiểu nhầm không.
3. **Kiểm trước khi giao:** `kiem.py` 0 LOI; xem bằng mắt mọi trang có đổi và trang ngay sau nó, so cả hình ảnh trang chứ không chỉ chữ; giải nén gói nguồn và biên dịch lại.
4. **Vẽ lại hình của nguồn:** đề xuất hình nào giữ, hình nào vẽ lại; làm một PDF đặt **hình gốc | hình vẽ lại** cạnh nhau, ghi rõ chỗ gốc sai; được duyệt mới đưa vào sổ.
5. **Rà toán cả sổ** ít nhất một lần trước bản cuối, theo `RA_SOAT_TOAN.md`.
