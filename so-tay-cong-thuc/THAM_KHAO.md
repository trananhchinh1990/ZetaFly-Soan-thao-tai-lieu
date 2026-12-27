# Tham khảo: giao diện, bìa, bẫy kĩ thuật, phương án đã bỏ

Chỉ đọc khi đổi giao diện, làm bìa, sửa lỗi dàn trang hoặc trước khi đề xuất thiết kế. Soạn nội dung không cần tệp này. Dấu **(TT)** là kinh nghiệm kĩ thuật, có thể bỏ.

## 1. Thông số cố định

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

Cỡ nhỏ hơn 10pt chỉ ở hai nơi: chú thích hình (8pt), chữ trong bảng (9pt khi cần vừa bảng).

**Màu.** Mỗi chủ đề một màu (`c1`…`c11`), dùng cho thanh chủ đề, ô số, tai trang, đầu trang, số trang, dấu đầu ý; phần còn lại đen và xám. Màu nhạt vừa phải, không dùng màu đậm đặc trên mảng lớn. Trang thông tin tác giả nền trắng. Nền công thức ôm sát công thức, không tràn hết dòng.

**Đã duyệt tô nền ở Toán 10:** dấu tam thức, Vi-ét, tổ hợp và Newton, côsin, sin và diện tích, tích vô hướng, khoảng cách và đường tròn, phương sai và xác suất.

## 2. Bảng
- **Thẻ `stthe`:** bo góc 0,8 mm; viền 0,4 pt (màu chủ đề 45%); tiêu đề nền màu chủ đề 70%, chữ trắng; cột nhãn nền nhạt, chữ màu chủ đề; kẻ dọc nhạt giữa các cột. Ô: đệm trên = dưới = 1,3 mm, đệm ngang 6 pt, hàng thấp nhất 6,4 mm, chữ căn giữa theo chiều dọc. Bảng gộp cột chỉ tách trang trước hàng tiêu đề phụ (a > 0, a < 0). **(TT)**
- **`\stxetdau`:** một đường dọc sau cột nhãn; không kẻ giữa −∞, +∞ và các khoảng; tại nghiệm là vạch mảnh đi qua số 0. Hàng cao 5,2 mm (tiêu đề có phân số 7,8 mm), rộng 100 mm.
- **Kiểu cũ** `bangkhaosat`, `bang` (chỉ khi sửa sổ đã có). Hàng cao theo 3 mức 8,1 / 11 / 12,6 mm: `\hcthuong`, `\hcphanso`, `\hclon`; `\hangcao` đặt ở đầu **mọi** ô trong hàng. Cột: `M{rộng}` giữa, `P{rộng}` trái, `C`/`L` tự giãn trong `tabularx`.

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

## 3. Hình
- Tỉ lệ riêng một ảnh: trong `tile_anh.tex`, `\stanhtile{FIG021}{0.1668}`. Phóng ảnh không được làm đổi chỗ nội dung giữa các trang.
- Hình học phẳng theo mục G22 của `QUY_TAC_VE_HINH.md` trong repo [ZetaFlyer-Mathtools](https://github.com/trananhchinh1990/ZetaFlyer-Mathtools); lệnh vẽ (góc, vạch, điểm, môi trường `hv`): `mau/hinh_tai_lieu.sty` ở repo đó. Lệnh đặt hình (`\hanghinh`, `\hc`): `hang_hinh.sty` ở đây. Cỡ kí hiệu: dấu vuông 1,4 mm (hình lớn 2 mm), cung góc 2,4–4 mm, vạch bằng nhau dài 1,7 mm; chú thích trên một dòng.
- Tiệm cận: màu `tcan` (`C62828`): `\draw[tcan,line width=0.8pt,dashed] (1,-3)--(1,3) node[tcan,right] {\(x=1\)};`

## 4. Bìa và in

1. Đủ **bìa trước + bìa sau** cùng bộ màu. Hình trên bìa đúng chương trình của lớp (Toán 11 không có dấu tích phân) và đại diện đủ các chủ đề.
2. Trang 2: tên sách, người biên soạn, liên hệ góp ý.
3. Nội dung bìa lệch 4,5 mm về phía xa gáy, bù phần gáy bị gấp.
4. Bìa sau là trang cuối. PDF A5 chỉ cần **số trang chẵn**: nếu lẻ thì thêm 1 trang "Ghi chú" ngay trước bìa sau (tự động trong `biasau.tex`).
5. Bản in: A4 ngang, 2 trang một mặt, in hai mặt rồi gấp đôi. Riêng tệp này cần **bội của 4**; phần thiếu bù bằng trang ghi chú ngay trước bìa sau, chỉ trong tệp đó (`booklet.tex` tự làm).

Trong nội dung không ngắt trang tay; ngưỡng sang trang của chủ đề là `\stconcho` = 0,24 (trang còn dưới 24% mới sang trang).

## 5. Đổi giao diện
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
| Giữ đề mục cùng n dòng sau, riêng một chỗ | `\muc[n]{…}{…}`, `\tieumuc[n]{…}{…}` |

## 6. Bẫy kĩ thuật đã gặp **(TT)**

- Đặt nội dung vào hộp (`\setbox`, `\vbox`) mà có `\color`: bọc `\color@begingroup … \color@endgroup`, nếu không màu lan ra chữ cả trang.
- TikZ `node` có `fill=white`: đặt màu chữ bằng `text=…`; viết tên màu trần sẽ ghi đè màu nền, ô thành đen.
- Chèn hình TikZ hoặc hộp giữa trang làm tăng khoảng cách đoạn và xô các trang sau: bọc trong nhóm có `\parskip0pt\nointerlineskip`.
- `\numexpr` chia có **làm tròn**; cần chia lấy phần nguyên thì dùng `\divide`.
- `\enlargethispage` có thể đẩy chữ chạm số trang: xem lại chân trang sau khi dùng.
- **Mục lục lệch một trang:** sau `\addcontentsline` có chỗ ngắt trang hợp lệ, đề mục sang trang sau còn số trang ghi trang trước. Phải có `\nobreak` ngay sau nó (`\muc` của `sotay.sty` v4.1 đã có). `kiem_sotay.py` so số trang trong mục lục với trang thật.
- **Bảng `longtable` sang trang mà mất hàng tiêu đề:** bảng vừa khít trang bị bộ ngắt trang thường cắt lại, không lặp tiêu đề. Cách chữa: kết thúc hàng cuối bằng `\\ \noalign{\nobreak\kern0pt}` trước `\end{longtable}`; nếu vẫn bị thì tăng mức phạt ngắt trang ở `\hline` (`\LT@@hline`, sửa trong `\AtBeginDocument` vì `colortbl` định nghĩa lại lệnh này). Xem bằng mắt đầu mọi trang có bảng nối tiếp.
- **Giảm `\arraystretch` của bảng làm bẹp hệ điều kiện trong ô:** `array`, `cases` bên trong thừa hưởng giá trị đó. Đặt lại `\renewcommand{\arraystretch}{1.05}` ngay trong ô.
- `\Needspace`, `\enlargethispage` đặt trước khi chốt nội dung: đổi nội dung là phải vá lại.
- `\arrayrulecolor` trong nội dung có tác dụng toàn cục, màu kẻ lan sang mọi bảng phía sau.
- `ctc`, `ctw`, `\hai`, `\anh`, `meo`: lệnh cũ, còn trong tệp kiểu chỉ để bản Toán 11 biên dịch được.

## 7. Phương án đã thử và bỏ (không đề xuất lại)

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
| Thu nhỏ, chừa chỗ riêng từng hình, từng trang để lấp chỗ trống | Người dùng yêu cầu luật chung (B6) |
| Chừa chỗ trước mọi đề mục đứng trước bảng, hình theo số dòng ước lượng | Thừa trang, nhiều trang hở hơn |
| Công cụ tự dựng nhiều vòng, so trang đề mục với trang khối sau rồi chừa thêm | Chạy rất lâu, không hội tụ tốt, thêm trang |
