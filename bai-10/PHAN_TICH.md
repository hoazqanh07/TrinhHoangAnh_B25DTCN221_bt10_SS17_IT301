# Phân tích và thiết kế: thứ tự lấy hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `priority_rank` | `label` (`str`) | `0` (`Hỏa tốc`), `1` (`Nhanh`), `2` (`Tiêu chuẩn`) | **Bẫy 1:** bỏ khoảng trắng, không phân biệt hoa/thường. **Bẫy 2:** nhãn sai → `-1` |
| `time_to_minutes` | `text` (`str`, `HH:MM`) | `int` (`0`–`1439`), vd `"08:05"` → `485` | **Bẫy 2:** sai định dạng/miền giá trị → `-1` |
| `dispatch_order` | `orders` (`list[tuple]`) | `list[str]`: đơn hợp lệ xếp trước, đơn lỗi xếp sau theo thứ tự nhận | **Bẫy 1–2:** chuẩn hóa nhãn, kiểm tra nhãn trước giờ. **Bẫy 3:** trùng mức & giờ xếp theo mã tăng dần. **Bẫy 4:** `[]` → `["Không có đơn"]`, không sửa `orders`. **Bẫy 5:** 5.003 đơn chạy < 1s |

## 2. Dữ liệu dùng để so sánh hai đơn

Mỗi đơn hợp lệ dùng tuple khóa: `key = (rank, minutes, code)` (`rank`: 0/1/2, `minutes`: 0–1439, `code`: mã đơn). So sánh `a[0] > b[0]` tự động xét đủ 3 quy tắc từ trái sang phải.

## 3. Chọn thuật toán

| Thuật toán | Số phép so sánh ước lượng (Bẫy 5) | Nhận xét |
|---|---|---|
| Selection | ~12,5 triệu | Luôn O(n^2), quá chậm |
| Bubble (có cờ) | ~12,5 triệu | Không nhanh: 3 đơn Hỏa tốc ở cuối chỉ nhích 1 vị trí/lượt → vẫn O(n^2) |
| Insertion | ~20.000 | Nhanh nhất trên dữ liệu gần xếp xong (O(n)) → **Chọn** |

## 4. Giải thuật từng bước và lưu đồ

- **B1:** `orders` rỗng → trả `["Không có đơn"]`.
- **B2:** Tạo `valid = []`, `skipped = []`.
- **B3:** Duyệt `(code, label, time_text)`: kiểm tra `priority_rank` trước, rồi `time_to_minutes`. Sai thì thêm dòng `Bỏ qua ...` vào `skipped`; đúng thì thêm `((rank, minutes, code), line)` vào `valid`.
- **B4:** Chạy Insertion sort trên `valid` theo `key`.
- **B5:** Trả `[line for _, line in valid] + skipped`.

```text
orders rỗng? → (Đúng) Trả ["Không có đơn"]
   ↓ (Sai)
Lọc từng đơn: sai ưu tiên/giờ → skipped | hợp lệ → valid (kèm key)
   ↓
Insertion sort valid theo key → Trả valid + skipped
```

## 5. Chạy tay kịch bản

Đơn hợp lệ sau khi lọc (`LZ1005`, `LZ1007` vào `skipped`): `[LZ1001, LZ1002, LZ1003, LZ1004, LZ1006, LZ0999]`

| Lượt `i` | Phần tử chèn | `valid` sau lượt |
|---|---|---|
| `1` | `LZ1002` | `[LZ1002, LZ1001]` |
| `2` | `LZ1003` | `[LZ1003, LZ1002, LZ1001]` |
| `3` | `LZ1004` | `[LZ1003, LZ1004, LZ1002, LZ1001]` |
| `4` | `LZ1006` | `[LZ1003, LZ1006, LZ1004, LZ1002, LZ1001]` |
| `5` | `LZ0999` | `[LZ0999, LZ1003, LZ1006, LZ1004, LZ1002, LZ1001]` |

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[("LZ01", " hỏa tốc ", "09:00"), ("LZ02", "NHANH", "08:00")]` | Chuẩn hóa thành `Hỏa tốc`, `Nhanh` | Khớp |
| `[("LZ01", "Siêu tốc", "08:00"), ("LZ02", "Nhanh", "24:00"), ("LZ03", "Nhanh", "8:05")]` | 3 dòng `Bỏ qua ...` đúng thứ tự nhận | Khớp |
| `[("LZ1006", "Hỏa tốc", "08:40"), ("LZ0999", "Hỏa tốc", "08:40"), ("LZ1003", "Hỏa tốc", "08:40")]` | `LZ0999`, `LZ1003`, `LZ1006` | Khớp |
| `[]` | `["Không có đơn"]`, không sửa list gốc | Khớp |
| 5.000 đơn Tiêu chuẩn + 3 đơn Hỏa tốc ở cuối | < 1s, 3 đơn Hỏa tốc đứng đầu | Khớp |
| `sample` trong `dieu_phoi.py` | 6 đơn đúng thứ tự + 2 dòng `Bỏ qua` | Khớp |

## 7. Độ phức tạp

- **Thời gian:** Tốt nhất O(n) (gần xếp xong), xấu nhất O(n^2) (ngược thứ tự).
- **Bộ nhớ phụ:** O(n) (lưu `valid`, `skipped` và list kết quả để không sửa `orders` gốc).
