# Luật chơi & Quy ước biên — Cờ Tướng Quân (Nhóm 1)

Tài liệu này khóa cứng toàn bộ luật để 5 gói code (Core, AI, UI, Test, Benchmark) chạy khớp nhau 100%.

## 1. Luật gốc theo đề bài (PDF tr.1–2)

- Bàn cờ lưới **5 × 5 = 25 giao điểm**. Mọi giao điểm nối ngang/dọc với giao điểm kề.
- **Đường chéo** chỉ tồn tại ở các điểm có `(r + c) % 2 == 0` (tổng cộng 56 cạnh: 40 ngang/dọc + 16 chéo).
- Mỗi lượt đi 1 quân/Tướng tới **ô trống liền kề** theo đường kẻ.
- Ô trung tâm `(2, 2)` (chỉ số `12`) chỉ được phép đi vào nếu phe đó **đã bắt ít nhất 1 quân địch**.
- **Chỉ Tướng được bắt quân:** nếu trên cùng 1 đường thẳng hoặc đường chéo có đường kẻ liên tiếp có dạng `Tướng(A) – Quân đồng minh(A) – Quân địch(B)`, thì Tướng(A) nhảy thế chỗ Quân(B), Quân(B) bị loại, quân giữa đứng yên.
- Thắng khi Tướng đối phương bị chiếu/ăn và không còn đường đi, hoặc đối phương bị bao vây hết nước đi.

## 2. Tám quy ước biên đã chốt (R1–R8)

| Mã | Tình huống | Quy ước chốt |
|---|---|---|
| **R1** | Quân "ở giữa" khi ăn có được là Tướng phe mình không? | **Được.** Bất kỳ quân nào cùng phe (Quân thường hoặc Tướng). |
| **R2** | "Chiếu/ăn Tướng" xử lý thế nào? | **Tướng được ăn Tướng. Tướng bị ăn hết là thua ngay.** Không lọc nước tự sát; UI chỉ hiện cảnh báo `"CHIẾU"` khi Tướng phe đang đi nằm trong tầm bị ăn. |
| **R3** | Phiên bản 2: phe 2 Tướng thua khi nào? | Khi **mất cả 2 Tướng** hoặc **hết nước đi**. Còn 1 Tướng vẫn tiếp tục chơi. |
| **R4** | Tướng nhảy ăn mà ô đáp là tâm `(2, 2)` khi `captured == 0`? | **Được phép.** Chính nước ăn đó mở khóa tâm. |
| **R5** | Luật hòa? | **Hòa** khi lặp cùng trạng thái (gồm lượt đi và trạng thái mở tâm của 2 phe) **3 lần**, hoặc **60 nửa lượt liên tiếp** không có quân nào bị bắt. |
| **R6** | Phe đi trước? | **Đỏ đi trước** ở cả 2 bản. Ở Bản 2, phe 2 Tướng là **Đỏ**. PvE cho người chọn cầm Đỏ hoặc Xanh. |
| **R7** | Ăn xong có được ăn liên hoàn trong cùng 1 lượt? | **Không.** Tối đa 1 nước ăn mỗi lượt. |
| **R8** | Bản 2 khi máy cầm Đỏ thì đặt 2 Tướng ở đâu? | Chọn 2 trong `{2, 6, 8}` (mặc định ngẫu nhiên; sau benchmark có thể đổi sang cặp tốt nhất). |

## 3. Tọa độ khởi tạo (`idx = 5*r + c`, tâm = `12`)

### Phiên bản 1 (Hình 2a — Đối xứng: 1T+9Q vs 1T+9Q)
```text
     c0  c1  c2  c3  c4
r0   Q   Q   T   Q   Q        Đỏ  : Tướng = 2  ; Quân = 0,1,3,4,5,6,8,9,14
r1   Q   Q   .   Q   Q        Xanh: Tướng = 22 ; Quân = 10,15,16,18,19,20,21,23,24
r2   x   .   *   .   Q        Trống: 7, 11, 12(tâm, khóa), 13, 17
r3   x   x   .   x   x
r4   x   x   T   x   x
```
> **Lưu ý kiểm thử (TC01):** Ngay nước đầu tiên Bản 1, Đỏ có đúng **7 nước hợp lệ**: 6 nước thường (`2→7, 6→7, 8→7, 6→11, 8→13, 14→13`) + 1 nước ăn (`2→10` qua quân giữa `6`).

### Phiên bản 2 (Hình 2b — Bất đối xứng: Đỏ 2 Tướng vs Xanh 1T+9Q)
```text
     c0  c1  c2  c3  c4
r0   .   .   ?   .   .        Đỏ  : 2 Tướng đặt vào 2 trong 3 ô ? = {2, 6, 8}
r1   .   ?   .   ?   .        Xanh: Tướng = 22 ; Quân = 14,15,16,18,19,20,21,23,24
r2   .   .   *   .   x        ⚠ Quân thứ 9 của Xanh ở (2,4)=14 (khác Bản 1!)
r3   x   x   .   x   x
r4   x   x   T   x   x
```
