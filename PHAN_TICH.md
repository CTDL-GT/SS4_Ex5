# Phân tích lỗi route_count

## 1. Liệt kê các cách đi

Mỗi chuỗi biểu diễn các bước tiến 1 hoặc 2 ô; tổng các số trong chuỗi bằng số ô.

- Bản đồ 2 ô (2 cách): `1-1`, `2`.
- Bản đồ 3 ô (3 cách): `1-1-1`, `1-2`, `2-1`.
- Bản đồ 4 ô (5 cách): `1-1-1-1`, `1-1-2`, `1-2-1`, `2-1-1`, `2-2`.

Do đó `route_count(0) = 1`: người chơi đã ở đích, nên có một cách hoàn tất mà không đi lượt nào. `route_count(1) = 1`: chỉ có bước `1`.

`return cells` sai vì nhánh `if cells <= 1` gom cả hai trạng thái về cùng một quy tắc: với `cells == 0` nó trả `0` thay vì `1`, và với `cells < 0` nó trả số âm thay vì `0`. Riêng `cells == 1` tình cờ đúng.

## 2. Ba câu hỏi cho hàm hiện tại

Mã cũ dùng `if cells <= 1: return cells`.

1. **Trường hợp cơ sở đúng chưa?** Chưa: 0 ô phải trả 1, số âm phải trả 0; chỉ 1 ô là đúng.
2. **Ghép kết quả bài toán con đúng chưa?** Có, với `cells > 1`, mọi cách đi bắt đầu bằng bước 1 hoặc bước 2, nên tổng `route_count(cells - 1) + route_count(cells - 2)` đúng.
3. **Mỗi lời gọi có tiến về trường hợp cơ sở không?** Có: hai tham số con đều nhỏ hơn `cells`, và với `cells > 1` chúng tiến dần tới `cells <= 1`.

Với mã cũ, `cells` âm được trả nguyên giá trị âm.

## 3. Cây lời gọi của route_count(5)

```text
route_count(5)
├── route_count(4)
│   ├── route_count(3)
│   │   ├── route_count(2)
│   │   │   ├── route_count(1)
│   │   │   └── route_count(0)
│   │   └── route_count(1)
│   └── route_count(2)
│       ├── route_count(1)
│       └── route_count(0)
└── route_count(3)
    ├── route_count(2)
    │   ├── route_count(1)
    │   └── route_count(0)
    └── route_count(1)
```

`route_count(3)` được gọi 2 lần; `route_count(2)` được gọi 3 lần. Cùng một giá trị tham số bị tính lại ở nhiều nhánh.

## 4. Đếm số lời gọi của cách đệ quy cũ

Để đo số lần gọi hàm (gồm cả lời gọi cơ sở), có thể dùng biến toàn cục như sau:

```python
calls = 0

def route_count_counted(cells):
    global calls
    calls += 1
    if cells <= 1:
        return cells
    return route_count_counted(cells - 1) + route_count_counted(cells - 2)

for n in (10, 20, 25):
    calls = 0
    route_count_counted(n)
    print(n, calls)
```

| n | Số lần gọi hàm |
|---:|---:|
| 10 | 177 |
| 20 | 21,891 |
| 25 | 392,835 |

Với cách đệ quy không ghi nhớ, số lời gọi tăng theo hàm mũ, cỡ `O(2^n)`. Ở n = 40 đã có hàng trăm triệu lời gọi (331,160,281), nên giao diện phải chờ rất lâu; n = 80 còn lớn hơn nhiều.

## 5. Cải thiện bằng ghi nhớ kết quả

`li_xi.py` dùng `@lru_cache(maxsize=None)`. Mỗi giá trị `cells` chỉ cần tính một lần. Khi gọi `route_count(80)` sau khi xóa cache, các trạng thái 80, 79, ..., 0 được tính đúng một lần: **81 lần tính thật sự**. Các lời gọi trùng lặp sau đó lấy kết quả từ cache. Thời gian là `O(n)` và bộ nhớ cache là `O(n)`.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Lý do |
|---:|---:|---|
| 0 | 1 | Đang ở đích, không đi lượt nào |
| 4 | 5 | Các cách đã liệt kê ở mục 1 |
| -3 | 0 | Số ô âm không có ý nghĩa |

Kết quả mẫu bổ sung: 1 → 1, 2 → 2, 5 → 8, 10 → 89, 40 → 165580141, 80 → 37889062373143906.
