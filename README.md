# ZetaFly – Soạn thảo tài liệu

> Kho này được chia sẻ cho cộng đồng. Bạn cứ tự do dùng, sửa và chia sẻ lại, để lan tỏa sự tích cực và tình yêu học tập.

Kho kĩ năng soạn tài liệu Toán bằng LaTeX: quy tắc, mẫu và công cụ kiểm tra. Dùng được với nhiều công cụ AI khác nhau, và người soạn cũng dùng trực tiếp được.

## Hai dạng tài liệu

| | [Tài liệu học tập](tai-lieu-hoc-tap/SKILL.md) | [Sổ tay công thức](so-tay-cong-thuc/SKILL.md) |
|---|---|---|
| Dùng cho | Lý thuyết, bài tập theo dạng, đề ôn | Tra cứu công thức |
| Khổ, cỡ chữ | A4, 12pt | A5, 10pt |
| Giao diện | `zetafly.cls` | `sotay.sty` |
| Sản phẩm | Bản giáo viên, bản học sinh | PDF A5, bản in A4 gấp đôi |
| Tài liệu gốc | Toán 12, nguyên hàm và tích phân | Sổ tay Toán 10, 11, 12 |

Mỗi thư mục gồm: `SKILL.md` (bắt đầu từ đây), các tệp `QUY_TAC_*.md`, `mau/` (biên dịch được ngay), `cong-cu/`. Dùng chung: [`RA_SOAT_TOAN.md`](RA_SOAT_TOAN.md), cách rà logic toán.

## Dùng với AI

**AI đọc được repo hoặc thư mục** (trợ lí lập trình, tác tử): mở repo và giao việc. Hướng dẫn chung nằm trong [`AGENTS.md`](AGENTS.md). Nếu công cụ không tự đọc, thêm câu:

> Đọc AGENTS.md và làm theo.

**AI chỉ chat, không đọc được repo:** gộp một kĩ năng thành một tệp rồi tải lên hoặc dán vào.

```bash
python3 gop_ngu_canh.py so-tay-cong-thuc     # tạo ngu_canh_so-tay-cong-thuc.md
python3 gop_ngu_canh.py tai-lieu-hoc-tap
```

Tệp gộp không chứa `.cls`, `.sty`: AI chỉ cần viết nội dung, còn biên dịch thì dùng tệp trong `mau/`.

**Đưa vào nơi quản lí kĩ năng:** `SKILL.md` là Markdown thường, có `name` và `description` ở đầu. Nén cả thư mục kĩ năng rồi tải lên nếu công cụ hỗ trợ.

## Cần cài
- TeX Live 2022 trở lên, có XeLaTeX.
- Phông: Times New Roman hoặc Liberation Serif; Fira Sans (cho sổ tay).
- Python 3.8 trở lên; `poppler-utils` (`pdfinfo`, `pdftotext`) cho công cụ kiểm sổ tay.

## Thêm một dạng tài liệu mới
1. Tạo thư mục mới có `SKILL.md`, `QUY_TAC_*.md`, `mau/`, `cong-cu/`.
2. Thêm một dòng vào bảng trong `AGENTS.md` và `README.md`, một mục vào `gop_ngu_canh.py`.
3. Chỉ ghi quy tắc đã được duyệt qua tài liệu thật; ghi cả phương án đã thử và bỏ.

## Giấy phép
Toàn bộ kho dùng giấy phép [CC BY 4.0](LICENSE) ([bản tóm tắt](https://creativecommons.org/licenses/by/4.0/deed.vi)). Bạn được dùng, sửa, chia sẻ lại, kể cả cho mục đích thương mại, miễn là ghi nguồn và nói rõ nếu có sửa đổi. Cách ghi:

> Nguồn: ZetaFly – Soạn thảo tài liệu, https://github.com/trananhchinh1990/ZetaFly-Soan-thao-tai-lieu, giấy phép CC BY 4.0.
