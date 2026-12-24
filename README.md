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

Mỗi thư mục gồm: `SKILL.md` (bắt đầu từ đây), `QUY_TAC_*.md` (cần khi soạn), `THAM_KHAO*.md` (chỉ khi đổi giao diện), `mau/` (biên dịch được ngay), `cong-cu/`. Dùng chung: [`RA_SOAT_TOAN.md`](RA_SOAT_TOAN.md), cách rà logic toán.

## Dùng cùng ZetaFlyer-Mathtools

[Mathtools](https://github.com/trananhchinh1990/ZetaFlyer-Mathtools) chuyển Word, PDF, ảnh thành LaTeX sạch (gói MathDB), vẽ lại hình, tính và thử toán. Repo này lo chuẩn đầu ra. Nối hai bên:

```bash
python3 tai-lieu-hoc-tap/cong-cu/nhap_mathdb.py <gói MathDB> <dự án> --ten bai1
```

## Kiểm một dự án

```bash
python3 kiem.py <thư mục dự án>           # kiểm mã nguồn, biên dịch 3 lần, tóm tắt lỗi
python3 kiem.py <thư mục dự án> --nhanh   # chỉ kiểm mã nguồn
python3 kiem.py --repo                    # sau khi sửa repo: tệp dùng chung, liên kết, hai mẫu
```

Lệnh tự nhận ra loại tài liệu. **LOI** là phải sửa, **XEM** là cần nhìn lại. Với tài liệu học tập, lệnh còn đối chiếu `\True` với lời giải, tự sinh phụ lục đáp án và dò lộ đáp án ở bản học sinh. Máy báo đạt không thay cho việc giải lại và nhìn trang.

## Dùng với AI

**AI đọc được repo hoặc thư mục** (trợ lí lập trình, tác tử): mở repo và giao việc. Hướng dẫn chung nằm trong [`AGENTS.md`](AGENTS.md). Nếu công cụ không tự đọc, thêm câu:

> Đọc AGENTS.md và làm theo.

**AI chỉ chat, không đọc được repo** (ChatGPT, DeepSeek, Gemini trên web…): gộp một kĩ năng thành một tệp rồi tải lên hoặc dán vào.

```bash
python3 gop_ngu_canh.py so-tay-cong-thuc     # tạo ngu_canh_so-tay-cong-thuc.md
python3 gop_ngu_canh.py tai-lieu-hoc-tap
```

Tệp gộp không chứa `.cls`, `.sty`: AI chỉ cần viết nội dung, còn biên dịch thì dùng tệp trong `mau/`.

**Đưa vào nơi quản lí kĩ năng:** đóng gói bằng lệnh dưới đây rồi tải tệp `.zip` lên. Không nén tay một thư mục: sẽ thiếu luật chung, `RA_SOAT_TOAN.md` và `kiem.py`.

```bash
python3 gop_ngu_canh.py so-tay-cong-thuc --zip   # tạo ki_nang_so-tay-cong-thuc.zip
```

**Đỡ tốn token:** mỗi cuộc trò chuyện chỉ giao một dạng hoặc một mục; xong thì mở cuộc mới, gửi lại tệp gộp và phần vừa làm.

## Cần cài
- TeX Live 2022 trở lên, có XeLaTeX.
- Phông: Times New Roman hoặc Liberation Serif; Fira Sans (cho sổ tay).
- Python 3.8 trở lên; `poppler-utils` (`pdfinfo`, `pdftotext`) cho công cụ kiểm.

## Thêm một dạng tài liệu mới
1. Tạo thư mục mới có `SKILL.md`, `QUY_TAC_*.md`, `mau/`, `cong-cu/`.
2. Thêm một dòng vào bảng trong `AGENTS.md` và `README.md`, một mục vào `gop_ngu_canh.py`, một nhánh nhận dạng vào `kiem.py`.
3. Chỉ ghi quy tắc đã được duyệt qua tài liệu thật; ghi cả phương án đã thử và bỏ.

## Giấy phép
Toàn bộ kho dùng giấy phép [CC BY 4.0](LICENSE) ([bản tóm tắt](https://creativecommons.org/licenses/by/4.0/deed.vi)). Bạn được dùng, sửa, chia sẻ lại, kể cả cho mục đích thương mại, miễn là ghi nguồn và nói rõ nếu có sửa đổi. Cách ghi:

> Nguồn: ZetaFly – Soạn thảo tài liệu, https://github.com/trananhchinh1990/ZetaFly-Soan-thao-tai-lieu, giấy phép CC BY 4.0.
