# Rà soát logic toán (dùng chung cho mọi dạng tài liệu)

Rút ra từ lần rà *Sổ tay công thức Toán 10* và *Toán 12* (12/2026). Các lỗi nêu dưới đây là lỗi thật đã lọt qua nhiều bản, vì người soạn chỉ kiểm chép đúng nguồn mà không kiểm nguồn có đúng toán không.

## 1. Đọc từng mệnh đề, hỏi tám câu

| Câu hỏi | Lỗi đã gặp |
|---|---|
| "Khi và chỉ khi" có đúng **cả hai chiều** không? | Menelaus với tỉ số không dấu: ba trung điểm có tích bằng 1 nhưng không thẳng hàng. Phải thêm: có một hoặc ba điểm nằm trên phần kéo dài của các cạnh |
| Trường hợp **biên** có bị bỏ sót không? (góc 0°, 180°, bằng nhau, trùng nhau) | a·b > 0 ⇔ "góc nhọn": sai khi hai vectơ cùng hướng. Đúng: 0° ≤ (a, b) < 90° với a, b khác vectơ-không |
| Mẫu số, căn, tan, góc với vectơ-không **có nghĩa** chưa? | So sánh a₁/a₂, b₁/b₂, c₁/c₂ mà không nêu a₂, b₂, c₂ khác 0. Phương trình đoạn chắn x/a + y/b + z/c = 1 thiếu abc ≠ 0 |
| Bảng hoặc công thức có **ngầm dùng thứ tự** không? | Bảng so sánh nghiệm dùng x₁ < x₂, α < β nhưng câu dẫn chỉ ghi "hai nghiệm phân biệt" |
| Biến chạy trên **tập nào**? | Mệnh đề ∀x ∈ M viết "với mọi x₀", thiếu x₀ ∈ M. "Đồng biến trên D" khi D gồm nhiều khoảng: sai với y = −1/x; phải ghi "trên từng khoảng của D". Hàm phân thức bậc nhất đơn điệu trên khoảng K: thêm điều kiện −d/c ∉ K |
| Dấu **giá trị tuyệt đối, bình phương** có nới rộng điều kiện không? | Hàm trùng phương, trục hoành chia đôi tam giác cực trị: ghi b² = 4√2·\|ac\|, nhưng khi ac < 0 trục hoành không cắt tam giác. Đúng: b² = 4√2·ac |
| **Tích có hướng**, hình chiếu, giao điểm có bị **suy biến** không? | Mặt phẳng qua A, B vuông góc (β) lấy vectơ pháp tuyến [n, AB]: bằng 0⃗ khi AB ⊥ (β). Đường vuông góc với cả d₁ và d₂: [u₁, u₂] = 0⃗ khi d₁ ∥ d₂ |
| **Hình và bảng** có đúng với công thức cạnh nó không? | Vectơ u = (−b; a) vẽ ngược chiều; mặt phẳng cắt mặt cầu mà H nằm trên mặt cầu; bảng xét dấu có kẻ dọc biến −∞ và nghiệm thành ô |

## 2. Thử số
- Mệnh đề ⇔, ⇒ và công thức: thử nhiều bộ số, **luôn có giá trị đặc biệt** (0, bằng nhau, đối nhau, cùng phương, trung điểm). Chỉ thử số ngẫu nhiên thì không bao giờ gặp các trường hợp biên ở mục 1.
- Công cụ: `kiem_menh_de.py` trong repo [ZetaFlyer-Mathtools](https://github.com/trananhchinh1990/ZetaFlyer-Mathtools), mẫu `mau/menh_de_example.yaml`. Chép đúng câu trong tài liệu, không tự thêm giả thiết. Công thức Oxyz khai bằng `vec3`, `diem3`, tích có hướng `tch(u,v)`. Không có công cụ này thì thử bằng vài dòng Python, hoặc tính tay với ít nhất một bộ số đặc biệt; ghi rõ đã thử bộ nào.
- Máy báo sai thì tính tay lại phản ví dụ rồi mới kết luận. Máy không thấy lỗi thì chỉ là "chưa gặp phản ví dụ", không phải đã chứng minh.

## 3. Báo cáo và sửa
1. **Sai chắc chắn:** sửa và báo lại, kèm trang, câu trước, câu sau.
2. **Chưa chặt chẽ, có thể là cách nói quen của SGK:** đưa vào bảng **Trang | Hiện tại | Đề xuất sửa**, chờ duyệt. Chỉ sửa đúng dòng được duyệt.
3. **Đề xuất bị bỏ qua:** ghi vào báo cáo, không đề xuất lại ở lần rà sau.
4. Ghi rõ **đã kiểm gì, bằng cách nào** (đọc, thử số, xem hình) và phần nào chưa kiểm.
5. Sửa chữ xong phải xem lại dàn trang: thêm nửa dòng cũng có thể đẩy đề mục xuống cuối trang.
