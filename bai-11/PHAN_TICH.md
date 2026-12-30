# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | list[int], int k | list tổng giá | k > n: []; k = 1: bản chép giá; k = n: một tổng |
| `cheapest_stay` | list[int], int k | tuple (ngày, tổng) | k > n: None; bằng giá chọn ngày sớm |
| `stays_within` | list[int], int k, int budget | list ngày | k > n: []; bằng ngân sách vẫn lấy |
| `stay_report` | list[int], int k, int budget | list hai chuỗi | k > n: một dòng báo thiếu đêm; không vừa ngân sách: không có ngày nào |

Cả bốn hàm báo ValueError khi k <= 0, bảng rỗng xử lý như k > n nếu k hợp lệ

## 2. Quy trình bốn bước

- Tính lại tổng k đêm ở mỗi ngày nhận phòng
- Hai cửa sổ liền nhau có k - 1 đêm giống nhau
- Dùng cửa sổ trượt, cộng đêm mới và trừ đêm cũ
- Đối chiếu với cách tính lại trên dữ liệu nhỏ và các trường hợp biên

## 3. Giải thuật window_totals và lưu đồ

- B1: Kiểm tra k, báo lỗi nếu k <= 0, trả [] nếu k > n
- B2: Tính tổng k đêm đầu và lưu vào totals
- B3: Duyệt i từ k đến n - 1, cập nhật total rồi thêm vào totals
- B4: Trả totals

```mermaid
flowchart TD
 A[Bắt đầu] --> B{k <= 0?}
 B -- Có --> C[Báo ValueError]
 B -- Không --> D{k > n?}
 D -- Có --> E[Trả list rỗng]
 D -- Không --> F[Tính tổng đầu, i = k]
 F --> G{i < n?}
 G -- Có --> H[Cộng đêm mới, trừ đêm cũ, lưu tổng]
 H --> I[Tăng i]
 I --> G
 G -- Không --> J[Trả totals]
```

## 4. Chạy tay k = 3

Tổng đầu là 2550, nhận ngày 0

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | 1200 | 800 | 2950 | 1 |
| 4 | 1200 | 800 | 3350 | 2 |
| 5 | 800 | 950 | 3200 | 3 |
| 6 | 750 | 1200 | 2750 | 4 |
| 7 | 750 | 1200 | 2300 | 5 |
| 8 | 800 | 800 | 2300 | 6 |
| 9 | 950 | 750 | 2500 | 7 |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `cheapest_stay([500,300,300,500,300,300],2)` | `(1, 600)` | `(1, 600)` |
| `window_totals([700],2)` | `[]` | `[]` |
| `window_totals([],2)` | `[]` | `[]` |
| `window_totals([700,800],1)` | `[700, 800]` | `[700, 800]` |
| `window_totals([700,800],2)` | `[1500]` | `[1500]` |
| `stays_within([700,800],1,700)` | `[0]` | `[0]` |
| `window_totals([700],0)` | ValueError | ValueError: số đêm phải lớn hơn 0 |
| 365000 đêm, k = 90000 | Dưới 2 giây | 0.0820 giây |

## 6. Độ phức tạp, số phép cộng

- Tính lại: O((n-k+1)k), bộ nhớ phụ O(1) nếu không tính kết quả và không cắt list
- Cửa sổ trượt: O(n), bộ nhớ O(n-k+1) để lưu các tổng, O(k) tạm thời khi cắt k đêm đầu
- Với n = 365000, k = 90000 có 275001 cửa sổ
- Tính lại từ tổng 0: 275001 × 90000 = 24750090000 phép cộng
- Cửa sổ trượt: 90000 + 275000 = 365000 phép cộng và 275000 phép trừ
- Nếu tính từ phần tử đầu thay vì 0 thì mỗi lần tính tổng đầu giảm một phép cộng
- Bộ test gốc đạt 6/6, thời gian đo trên môi trường kiểm thử
