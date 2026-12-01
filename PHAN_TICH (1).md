# Phân tích: Giảm giá hàng loạt

## 1. Input / Output của từng hàm

| Hàm | Input | Output |
|---|---|---|
| `discounted_price(price, percent)` | `price`: int (đồng), `percent`: int | int: giá sau giảm, làm tròn xuống nghìn, tối thiểu 1000 |
| `apply_discount_in_place(prices, percent)` | `prices`: list int, `percent`: int | `None` (giá mới ghi thẳng vào `prices`) |
| `discounted_copy(prices, percent)` | `prices`: list int, `percent`: int | list int mới, cùng thứ tự, `prices` giữ nguyên |
| `total_after_discount(prices, percent)` | `prices`: list int, `percent`: int | int: tổng giá sau giảm |

Các trường hợp đặc biệt:

- **Phần trăm sai** (0, 91, 95, -5): cả bốn hàm báo `ValueError("Phần trăm giảm phải từ 1 đến 90.")`. Riêng gian hàng trống thì không có sản phẩm nào để tính nên không phát sinh lỗi.
- **Làm tròn:** 99.000đ giảm 15% là 84.150đ, kết quả 84000 (làm tròn xuống, không phải gần nhất).
- **Giá sàn:** 1.500đ giảm 15% là 1.275đ, làm tròn xuống thành 1000. Nếu giá làm tròn ra 0 (ví dụ 500đ giảm 50%) thì nâng lên 1000.
- **Xem trước:** `discounted_copy` trả về list mới, list gốc không đổi.
- **Áp dụng:** `apply_discount_in_place` trả về `None`, nên không được viết `prices = apply_discount_in_place(...)`.
- **Gian hàng trống** `[]`: `apply` trả về `None`, `copy` trả về `[]`, `total` trả về 0.

## 2. Công thức làm tròn xuống đến nghìn đồng (chỉ dùng số nguyên)

Giá sau giảm = `price * (100 - percent) / 100`. Làm tròn xuống đến nghìn: chia 1000 lấy phần nguyên rồi nhân lại 1000.

Gộp hai phép chia nguyên liên tiếp (chia 100 rồi chia 1000) thành một phép chia 100000 mà kết quả không đổi:

```
rounded = price * (100 - percent) // 100000 * 1000
result  = max(rounded, 1000)
```

Kiểm tra với giảm 15% (nhân với 85):

| Giá gốc | price × 85 | // 100000 | × 1000 | Sau giá sàn |
|---|---|---|---|---|
| 259.000 | 22.015.000 | 220 | 220.000 | 220.000 |
| 99.000 | 8.415.000 | 84 | 84.000 | 84.000 |
| 1.500 | 127.500 | 1 | 1.000 | 1.000 |

Cả ba khớp với ví dụ trong đề (220.000, 84.000 và 1.000).

## 3. Hình bộ nhớ sau khi gọi từng hàm

Gọi `shop_prices` là list giá của gian hàng.

**`apply_discount_in_place(shop_prices, 15)`: có 1 list**

```
shop_prices ──┐
              ├──▶ [220000, 84000, 1266000, 1000]   (cùng một list, giá bị sửa tại chỗ)
prices ───────┘
```

Tên `prices` trong hàm và `shop_prices` bên ngoài là hai tên trỏ vào cùng một list. Hàm sửa từng ô của list đó.

**`discounted_copy(shop_prices, 15)`: có 2 list**

```
shop_prices ──▶ [259000, 99000, 1490000, 1500]      (giữ nguyên)
preview ──────▶ [220000, 84000, 1266000, 1000]      (list mới)
```

**`total_after_discount(shop_prices, 15)`: có 1 list**

```
shop_prices ──▶ [259000, 99000, 1490000, 1500]      (không đổi)
total ────────▶ 1571000                             (chỉ là một con số)
```

## 4. Kiểm tra `percent` trong `discounted_price`

- Trong `discounted_copy` với 200.000 sản phẩm, phép kiểm tra chạy **200.000 lần**, mỗi sản phẩm một lần.
- Không làm đổi Big-O: mỗi lần kiểm tra chỉ là 2 phép so sánh, tốn O(1), nên cả hàm vẫn là O(n).
- `apply_discount_in_place` với `percent` sai **không để lại list giảm giá một nửa**. Mọi sản phẩm dùng chung một `percent`, nên lỗi nổ ngay ở sản phẩm đầu tiên, trước khi có ô nào bị ghi đè. List vẫn nguyên như cũ.

## 5. Độ phức tạp

n là số sản phẩm.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

- Với gian hàng 200.000 sản phẩm, chỉ **`discounted_copy`** tạo thêm 200.000 phần tử (list kết quả).
- Màn hình "Áp dụng" không dùng lại `discounted_copy` rồi gán đè vì hai lý do:
  - Viết `prices = discounted_copy(prices, percent)` trong hàm chỉ đổi tên `prices` cục bộ sang list mới, list của gian hàng bên ngoài không bị sửa gì.
  - Viết `prices[:] = discounted_copy(prices, percent)` thì sửa được list gốc, nhưng vẫn phải tạo ra list tạm 200.000 phần tử, trái với yêu cầu không được tạo thêm list nào.
