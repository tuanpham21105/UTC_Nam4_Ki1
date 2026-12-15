# Bài 2: Câu hỏi ôn tập (Hình thái học ảnh)

## 1. Định nghĩa các phép toán tập hợp

- **Tịnh tiến:** (A)ₓ = {a + x | a ∈ A}, dịch toàn bộ A theo vectơ x.
- **Phản xạ:** Â = {−a | a ∈ A}, lấy đối xứng A qua gốc tọa độ.
- **Bù:** Aᶜ = {x | x ∉ A}, gồm các điểm không thuộc A.
- **Hiệu:** A − B = A ∩ Bᶜ = {x | x ∈ A, x ∉ B}.

## 2. Phần tử cấu trúc (SE)

SE là tập nhỏ (mẫu/"đầu dò") dùng để quét qua ảnh và kiểm tra, biến đổi cấu trúc cục bộ.

**Ảnh hưởng:**

- **Hình dạng:** quyết định hướng và đặc trưng bị tác động. SE chữ thập chỉ xử lý theo hướng ngang/dọc, SE vuông xử lý đều theo cả 8 hướng, SE đường thẳng chỉ ảnh hưởng theo một hướng, SE tròn giữ hình dạng tự nhiên.
- **Kích thước:** SE càng lớn thì hiệu ứng càng mạnh. Xói mòn loại bỏ được đối tượng lớn hơn, giãn nở lấp được khe/lỗ rộng hơn, nhưng mất nhiều chi tiết hơn và tốn tính toán hơn.

## 3. Xói mòn và giãn nở

- **Xói mòn:** A ⊖ B = {z | (B)ᵤ ⊆ A}. Điểm z được giữ lại nếu SE đặt tại z nằm hoàn toàn trong A.
  *Hiệu ứng:* đối tượng co lại, loại bỏ nhiễu nhỏ, tách các đối tượng dính nhau, mở rộng lỗ.
- **Giãn nở:** A ⊕ B = {z | (B̂)ᵤ ∩ A ≠ ∅}. Điểm z được giữ nếu SE (phản xạ) đặt tại z giao với A.
  *Hiệu ứng:* đối tượng nở ra, lấp lỗ và khe hẹp, nối các đối tượng gần nhau.

## 4. Tính đối ngẫu giữa xói mòn và giãn nở

Cần chứng minh: (A ⊖ B)ᶜ = Aᶜ ⊕ B̂.

(A ⊖ B)ᶜ = {z | (B)ᵤ ⊄ A}
= {z | (B)ᵤ ∩ Aᶜ ≠ ∅} (vì B ⊄ A nghĩa là có phần tử của B nằm ngoài A)
= Aᶜ ⊕ B̂ ∎

Tương tự, (A ⊕ B)ᶜ = Aᶜ ⊖ B̂. Vậy xói mòn ảnh nền chính là giãn nở đối tượng (và ngược lại).

## 5. Phép mở, phép đóng và tính lũy đẳng

- **Mở:** A ∘ B = (A ⊖ B) ⊕ B. Làm mịn đường viền, cắt cầu nối hẹp, loại các chi tiết nhỏ hơn SE.
- **Đóng:** A • B = (A ⊕ B) ⊖ B. Lấp lỗ nhỏ và khe hẹp, nối các phần gần nhau.

**Vì sao lũy đẳng:** (A∘B)∘B = A∘B và (A•B)•B = A•B.
Mở là hợp của mọi bản sao của B nằm gọn trong A. Sau lần mở đầu tiên, kết quả đã được phủ hoàn toàn bởi các bản sao B, nên mở lần nữa không loại thêm gì. Đóng lũy đẳng theo đối ngẫu. Do đó lặp lại phép mở/đóng với cùng SE không thay đổi kết quả.

## 6. So sánh phép mở với phép xói mòn về kích thước đối tượng

Xói mòn làm *toàn bộ* đối tượng co nhỏ lại (kích thước giảm theo SE). Mở = xói mòn rồi giãn nở, nên phần đối tượng đủ lớn chứa được SE được khôi phục về kích thước gần như ban đầu, chỉ các chi tiết nhỏ hơn SE bị loại bỏ hẳn.

→ Mở giữ kích thước đối tượng, còn xói mòn làm nó nhỏ đi.

## 7. Thuật toán trích biên và lấp lỗ

**Trích biên:**

- Biên trong: β(A) = A − (A ⊖ B)
- Biên ngoài: (A ⊕ B) − A
- B thường là SE 3×3 (vuông hoặc chữ thập).

**Lấp lỗ:** chọn điểm X₀ nằm bên trong lỗ, lặp

Xₖ = (Xₖ₋₁ ⊕ B) ∩ Aᶜ, k = 1, 2, …

đến khi Xₖ = Xₖ₋₁. Kết quả A ∪ Xₖ là vùng đã được lấp lỗ. Ở đây B là SE chữ thập (kết nối-4) và phép giao với Aᶜ giữ cho vùng lan không vượt qua biên.

## 8. Thuật toán trích thành phần liên thông; kết nối-4, kết nối-8

Chọn điểm khởi đầu X₀ thuộc A, lặp

Xₖ = (Xₖ₋₁ ⊕ B) ∩ A

đến khi Xₖ = Xₖ₋₁. Khi đó Xₖ là một thành phần liên thông chứa X₀. Lặp lại với điểm chưa gán nhãn để tìm các thành phần còn lại.

- **Kết nối-4:** các pixel liên thông nếu kề nhau theo 4 hướng (trên, dưới, trái, phải) → dùng SE chữ thập.
- **Kết nối-8:** kề nhau theo cả 8 hướng, gồm cả đường chéo → dùng SE vuông 3×3.

## 9. Hit-or-miss dùng để làm gì? Ví dụ

Dùng để **phát hiện một hình dạng/cấu hình pixel cụ thể** (khớp mẫu) trong ảnh nhị phân, dựa trên hai SE: B₁ cho đối tượng, B₂ cho nền:

A ⊛ B = (A ⊖ B₁) ∩ (Aᶜ ⊖ B₂)

*Ví dụ:* tìm điểm cô lập (pixel 1 mà cả 8 lân cận đều là 0), hoặc phát hiện các góc, điểm cuối đường. Nó cũng là cơ sở của các thuật toán làm mảnh (thinning) và tỉa nhánh (pruning).

## 10. Top-hat giải quyết bài toán gì trong phân vùng ảnh?

Top-hat giải quyết bài toán **nền không đồng đều** (chiếu sáng không đều) khiến ngưỡng hóa toàn cục thất bại.

- **White top-hat:** T(f) = f − (f ∘ B), trích các đối tượng sáng nhỏ hơn SE trên nền tối.
- **Black top-hat:** (f • B) − f, trích các đối tượng tối nhỏ hơn SE trên nền sáng.

Phép mở/đóng ước lượng nền, trừ đi sẽ loại bỏ nền biến thiên chậm, giúp việc phân ngưỡng và tách đối tượng (ví dụ ký tự, hạt, tế bào) ổn định hơn.
