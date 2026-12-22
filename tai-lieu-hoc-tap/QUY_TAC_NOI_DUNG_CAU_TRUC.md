# Quy tắc nội dung và cấu trúc: tài liệu học tập (v1.0)

Rút ra từ tài liệu *Toán 12 – Chương IV. Nguyên hàm và tích phân* (v1 → v18, tháng 12/2026). Phần giao diện và lệnh nằm ở [`QUY_TAC_GIAO_DIEN_ZETAFLY.md`](QUY_TAC_GIAO_DIEN_ZETAFLY.md).

**Từ dùng.** "Người dùng" là giáo viên giao việc. "AI" là bất kì công cụ AI nào đang soạn. Dòng có dấu **(TT)** là kinh nghiệm kĩ thuật, có thể bỏ.

## 1. Nguyên tắc với nội dung gốc

1. Giữ nguyên bài tập gốc. Chỉ sửa khi có lỗi toán, và ghi lại: vị trí, sai gì, sửa thành gì.
2. Không chắc thì giữ bản gốc và ghi cảnh báo. Không đoán.
3. Chỉ thêm bài mới khi được yêu cầu. Bài mới ưu tiên đáp số đẹp.
4. Muốn xóa hoặc rút bớt câu: lập danh sách kèm lí do từng câu, chờ người dùng duyệt rồi mới xóa.
5. Giải lại độc lập để kiểm đáp án của mọi câu mới hoặc câu có sửa.
6. Chỉ lấy tài liệu của người khác khi người dùng cho phép, và ghi nguồn.

## 2. Cấu trúc một chương

```
Bìa → Mục lục → Bài 1 → Bài 2 → … → Đề ôn tập chương → Đáp án (bản học sinh)
```

Mỗi bài:

```
A. Lý thuyết
B. Bài tập theo dạng
   DẠNG 1. TÊN DẠNG
      khung Phương pháp (các bước giải)
      Ví dụ mẫu (có lời giải chi tiết)
      Bài tập
   DẠNG 2. …
```

1. Chia dạng theo **kĩ năng cần làm**, không theo nguồn của câu hỏi.
2. Bài tập SGK xếp vào đúng dạng của nó, đối xử như mọi câu khác, không tách mục riêng.
3. Đầu mỗi dạng có khung **Phương pháp**, viết theo bước.
4. Mỗi dạng có 1–2 **ví dụ mẫu**, lấy từ câu dễ và đúng phương pháp của dạng.
5. Tên dạng phải nổi rõ để người đọc thấy chỗ bắt đầu dạng mới.

## 3. Thứ tự câu trong một dạng

1. Ví dụ mẫu đứng đầu.
2. Sau đó xếp **từ dễ đến khó**. Dạng đông câu chia ba chặng: nền tảng (mức 1–2), vận dụng (mức 3), nâng cao (mức 4).
3. Trong mỗi chặng: trắc nghiệm A–B–C–D → đúng–sai → trả lời ngắn → tự luận.

## 4. Đánh số

1. Câu trong bài: **Câu [dạng].[số]**, ví dụ Câu 2.15. Ví dụ mẫu dùng chung dãy số đó: Ví dụ 2.1, Ví dụ 2.2, rồi Câu 2.3.
2. Bài có nhiều mục lớn thì thêm chữ của mục: Câu A1.3, Câu B2.5.
3. Đề ôn tập: đánh lại từ 1 ở mỗi phần I, II, III.
4. Mỗi câu có một mã cố định trong `\begin{ex}{mã}`. Đổi thứ tự thì đổi số in ra, không đổi mã.

## 5. Hai bản: giáo viên và học sinh

Hai bản dùng **chung một nguồn** `parts/`, chỉ khác tùy chọn lớp `[hocsinh]`.

| Thành phần | Giáo viên | Học sinh |
|---|---|---|
| Lời giải ví dụ mẫu | có | có |
| Lời giải bài tập | có | không |
| Đáp án | gạch chân, bảng sau mỗi đề | chỉ ở phụ lục cuối |
| Mức độ, số bài SGK, nguồn | có | không |
| Tên loại câu, tên chặng | có | không |

Bản học sinh phải đơn giản, tường minh: bỏ mọi ghi chú không giúp học sinh học. Chữ **Lời giải** in đậm, căn giữa.

**Kiểm lộ đáp án** trước khi phát: không còn gạch chân ở phương án đúng, không còn dòng "Đáp án:" trong thân bài.

## 6. Lượng bài

1. Tránh gây áp lực: không để cùng một kĩ năng lặp lại nhiều lần với cùng khuôn câu.
2. Khi được yêu cầu rút gọn: giữ câu SGK, giữ câu mức 4, mỗi loại câu trong dạng còn ít nhất 2 câu. Bỏ trước câu giống câu khác nhất.
3. Không cố giữ câu trùng: hai câu cùng dữ kiện thì đề xuất bỏ một.

## 7. Trình bày

1. Không ép ngắt trang trong nội dung. Dùng `\Needspace` có điều kiện để giữ đề đi cùng hình, tiêu đề đi cùng nội dung.
2. Không đổi hình gốc sang hình vẽ mới khi chưa được đồng ý; nếu vẽ lại thì giữ đúng số liệu.
3. Bìa: hình minh họa đúng chủ đề chương, căn giữa trang, không ghi tên bộ sách.

## 8. Kiểm trước khi giao

1. Lint giao diện: 0 vi phạm.
2. Cả hai bản biên dịch 0 lỗi, không thiếu kí tự. Dòng tràn lề phải xem lại.
3. Số câu, nhãn câu, đáp án khớp với bản trước (trừ thay đổi đã duyệt).
4. Xem bằng mắt **mọi trang của cả hai bản**: trang trống, tiêu đề rơi cuối trang, hình tách khỏi đề. Nếu chỉ xem được một phần thì nói rõ đã xem trang nào.
5. Tên tệp có số phiên bản. Giao: PDF giáo viên, PDF học sinh, gói nguồn.

## 9. Ngoại lệ đã có

*Toán 12 – Chương III (thống kê)*: không hiện tên dạng, chỉ chia bốn phần tự luận / trắc nghiệm / đúng–sai / trả lời ngắn; làm tròn đến hàng phần mười. Quy tắc này chỉ áp dụng cho chương đó.
