# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lô theo hạn dùng** | Chọn menu `1` (`str`). Dữ liệu kho `lots` (`list[list[str]]`, không nhập thêm). | In từng lô trên bản sao đã sắp xếp tăng dần theo `(hạn dùng, mã lô)` dạng:<br>`<mã> \| <tên thuốc> \| <YYYY-MM-DD>`<br>Ví dụ: `L04 \| Siro ho \| 2026-08-05` | - **Bẫy 3 (cùng hạn dùng):** hai lô cùng ngày, mã nhỏ hơn đứng trước (ví dụ `L07` trước `L09`).<br>- **Bẫy 4 (kho trống):** nếu `lots` rỗng thì in `Kho trống`.<br>- **Bẫy 5 (kho lớn gần xếp xong):** 3.001 lô sắp xếp xong trong dưới 1 giây bằng Insertion sort trên bản sao, không sửa `lots` gốc. |
| **2. Nhập lô mới** | Chọn menu `2` (`str`), rồi nhập 3 chuỗi (`str`):<br>- `Mã lô:` (`code`)<br>- `Tên thuốc:` (`drug`)<br>- `Hạn dùng (YYYY-MM-DD):` (`date_text`) | Chuẩn hóa `code` (bỏ khoảng trắng hai đầu, viết hoa) và `drug`, `date_text` (bỏ khoảng trắng hai đầu); thêm `[code, drug, date]` vào cuối `lots`; in:<br>`Đã nhập lô <MÃ>` | - **Bẫy 1 (ngày sai dạng):** nhập `2027-1-10`, `10/01/2027`, `2027-13-01`, `2027-00-10`, `2027-01-32`, `2019-05-05`, `abcd-ef-gh`, `""` $\rightarrow$ `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`<br>- **Bẫy 2 (mã trùng / rỗng / viết thường):** `l02` trùng `L02` $\rightarrow$ `Lỗi: Mã lô đã có: L02`; mã toàn khoảng trắng $\rightarrow$ `Lỗi: Mã lô không được để trống`; tên thuốc toàn khoảng trắng $\rightarrow$ `Lỗi: Tên thuốc không được để trống`. Mọi lỗi đều không làm đổi `lots`. |
| **3. Xuất lô hết hạn trước** | Chọn menu `3` (`str`). Không nhập thêm. | Tìm lô có `(hạn dùng, mã lô)` nhỏ nhất, xóa khỏi `lots`, in:<br>`Xuất lô <mã> (<tên thuốc>, hạn <YYYY-MM-DD>)` | - **Bẫy 3 (cùng hạn dùng):** hai lô cùng hạn dùng sớm nhất thì lô có mã nhỏ hơn theo thứ tự từ điển được xuất trước.<br>- **Bẫy 4 (kho trống):** khi `lots` rỗng $\rightarrow$ `Lỗi: Kho trống` (kho vẫn rỗng, chương trình tiếp tục). |
| **4. Lô đã hết hạn tính đến ngày** | Chọn menu `4` (`str`), rồi nhập chuỗi ngày kiểm tra (`today_text`, `str`) tại `Tính đến ngày (YYYY-MM-DD):`. | Lọc các lô có `hạn dùng < today_text` (sắp theo `(hạn dùng, mã lô)`). Nếu có, in từng lô dạng `<mã> \| <tên thuốc> \| <YYYY-MM-DD>`. | - **Bẫy 1 (ngày kiểm tra sai dạng):** ví dụ `2027/01/10` $\rightarrow$ `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`.<br>- **Bẫy 4 (ranh giới ngày & không có lô hết hạn):** lô có hạn dùng đúng bằng `today_text` (`hạn dùng == today_text`) **chưa** tính là hết hạn; nếu không có lô nào thỏa mãn thì in `Không có lô hết hạn`. |
| **5. Thoát & Lựa chọn menu sai** | Chọn menu `5` (`str`) hoặc chuỗi khác (`'7'`, `''`, ...). | Khi chọn `5`: in `Còn <số_lô> lô trong kho. Tạm biệt!` và kết thúc vòng lặp. | - Nhập lựa chọn ngoài `1`–`5` (ví dụ `7`): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính. Không dừng chương trình vì bất kỳ lỗi nhập liệu nào. |

---

## 2. Luồng chương trình

### Quy trình tổng quát (`main.py`)
1. Khởi tạo kho mẫu `lots = make_lots()`.
2. Lặp vô hạn cho tới khi người dùng chọn `5` (hoặc kết thúc luồng nhập):
   - Gọi `show_menu()` để in menu chính (5 chức năng).
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Rẽ nhánh theo `choice`:
     - **`'1'`**: Nếu `lots` rỗng thì in `Kho trống`; ngược lại gọi `sort_by_expiry(lots)` rồi `show_lots(...)`.
     - **`'2'`**: Đọc đủ 3 dòng `code`, `drug`, `date_text`. Trong `try ... except ValueError`: gọi `add_lot(lots, code, drug, date_text)`; thành công thì in `Đã nhập lô <mã>`, có lỗi thì in `Lỗi: <thông báo>`.
     - **`'3'`**: Trong `try ... except ValueError`: gọi `next_to_sell(lots)` lấy `[code, drug, date]` và in `Xuất lô <code> (<drug>, hạn <date>)`; có lỗi thì in `Lỗi: <thông báo>`.
     - **`'4'`**: Đọc `today_text`. Trong `try ... except ValueError`: gọi `expired(lots, today_text)`; nếu kết quả rỗng in `Không có lô hết hạn`, ngược lại gọi `show_lots(...)`; có lỗi ngày thì in `Lỗi: <thông báo>`.
     - **`'5'`**: In `Còn <len(lots)> lô trong kho. Tạm biệt!` và thoát vòng lặp (`break`).
     - **Khác**: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

### Mã giả chi tiết

```text
CHƯƠNG TRÌNH CHÍNH:
    lots <- make_lots()
    LẶP VÔ HẠN:
        show_menu()
        choice <- strip(NHẬP("Chọn chức năng (1-5): "))
        NẾU choice == "1":
            NẾU lots rỗng:
                IN "Kho trống"
            NGƯỢC LẠI:
                show_lots(sort_by_expiry(lots))
        NGƯỢC NẾU choice == "2":
            code <- NHẬP("Mã lô: ")
            drug <- NHẬP("Tên thuốc: ")
            date_text <- NHẬP("Hạn dùng (YYYY-MM-DD): ")
            THỬ:
                added_code <- add_lot(lots, code, drug, date_text)
                IN "Đã nhập lô " + added_code
            BẮT ValueError AS err:
                IN "Lỗi: " + err
        NGƯỢC NẾU choice == "3":
            THỬ:
                code, drug, date <- next_to_sell(lots)
                IN "Xuất lô " + code + " (" + drug + ", hạn " + date + ")"
            BẮT ValueError AS err:
                IN "Lỗi: " + err
        NGƯỢC NẾU choice == "4":
            today_text <- NHẬP("Tính đến ngày (YYYY-MM-DD): ")
            THỬ:
                expired_lots <- expired(lots, today_text)
                NẾU expired_lots rỗng:
                    IN "Không có lô hết hạn"
                NGƯỢC LẠI:
                    show_lots(expired_lots)
            BẮT ValueError AS err:
                IN "Lỗi: " + err
        NGƯỢC NẾU choice == "5":
            IN "Còn " + len(lots) + " lô trong kho. Tạm biệt!"
            THOÁT VÒNG LẶP
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

---

## 3. So sánh ngày dạng chuỗi

Khi so sánh hai chuỗi trong Python (hay phần lớn ngôn ngữ lập trình), phép so sánh sử dụng **thứ tự từ điển** (lexicographical order): duyệt từng cặp ký tự cùng vị trí từ trái sang phải theo mã Unicode/ASCII (với các chữ số `'0'`–`'9'`, `'0' < '1' < ... < '9'`), dừng ngay tại vị trí đầu tiên khác nhau.

- **Vì sao `YYYY-MM-DD` so sánh như chuỗi luôn đúng thứ tự ngày:**
  1. **Thứ tự đơn vị giảm dần từ trái sang phải:** Năm (`YYYY`, lớn nhất) đứng trước, đến Tháng (`MM`), rồi mới đến Ngày (`DD`, nhỏ nhất).
  2. **Độ dài cố định (zero-padded):** Năm luôn đủ 4 chữ số, tháng và ngày luôn đủ 2 chữ số (có `0` ở đầu nếu nhỏ hơn 10), dấu `-` luôn ở đúng vị trí 4 và 7.
  3. Do mọi vị trí tương ứng đều cùng đơn vị và cùng trọng số thập phân, ký tự đầu tiên khác nhau giữa hai chuỗi luôn thuộc về **đơn vị thời gian lớn nhất có sự khác biệt** và ở **hàng chữ số cao nhất** khác nhau. Vì vậy thứ tự từ điển trùng khớp hoàn toàn với thứ tự thời gian.

- **Vì sao `DD/MM/YYYY` so sánh như chuỗi lại sai:**
  - Đơn vị nhỏ nhất (**ngày `DD`**) lại đứng ở đầu chuỗi, còn đơn vị lớn nhất (**năm `YYYY`**) đứng cuối chuỗi. Phép so sánh chuỗi sẽ quyết định thứ tự dựa vào số ngày trước khi kịp xét tới tháng và năm.

- **Ví dụ minh họa:**
  So sánh ngày **01/12/2026** và ngày **15/03/2026** (hoặc **15/03/2027**):
  - Ở dạng `DD/MM/YYYY`: `"01/12/2026" < "15/03/2026"` cho kết quả **ĐÚNG về chuỗi** (`'0' < '1'` ngay ký tự đầu tiên), tức kết luận **01/12/2026 trước 15/03/2026 — SAI** về thời gian (tháng 12 muộn hơn tháng 3). Tương tự `"01/12/2027" < "15/03/2026"` cũng kết luận sai năm sau trước năm trước.
  - Ở dạng `YYYY-MM-DD`: `"2026-12-01" > "2026-03-15"` (khác nhau ở vị trí tháng: `'1' > '0'`), và `"2027-12-01" > "2026-03-15"` (khác nhau ở vị trí năm: `'7' > '6'`) — **ĐÚNG** hoàn toàn thứ tự thời gian.

---

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### 4.1. Giải thuật từng bước trên bản sao (`sort_by_expiry`)
Khóa so sánh của mỗi lô `lot` là bộ `(lot[2], lot[0])`, tức `(hạn dùng, mã lô)`: so hạn dùng tăng dần trước; nếu hạn dùng bằng nhau thì so mã lô tăng dần.

1. Tạo bản sao độc lập để không làm thay đổi danh sách gốc: `result = [lot[:] for lot in lots]`.
2. Nếu `len(result) <= 1`, trả về `result`.
3. Lặp chỉ số `i` từ `1` đến `len(result) - 1` (phần đoạn `result[0..i-1]` luôn đã được sắp xếp):
   - Lưu phần tử đang xét: `current = result[i]`, khóa `current_key = (current[2], current[0])`.
   - Đặt `j = i - 1`.
   - Trong khi `j >= 0` và `(result[j][2], result[j][0]) > current_key`:
     - Dịch phần tử `result[j]` sang phải 1 ô: `result[j + 1] = result[j]`.
     - Giảm `j = j - 1`.
   - Chèn `current` vào vị trí đúng vừa tìm được: `result[j + 1] = current`.
4. Trả về `result`.

### 4.2. Lưu đồ giải thuật

```mermaid
flowchart TD
    Start(["Bắt đầu sort_by_expiry(lots)"]) --> Copy["result = bản sao từng lô của lots; n = len(result)"]
    Copy --> InitI["i = 1"]
    InitI --> CheckI{"i < n ?"}
    CheckI -- Không --> End(["Trả về result"])
    CheckI -- Có --> SaveCur["current = result[i]; key = (current[2], current[0]); j = i - 1"]
    SaveCur --> CheckJ{"j >= 0 và (result[j][2], result[j][0]) > key ?"}
    CheckJ -- Có --> Shift["result[j + 1] = result[j]; j = j - 1"]
    Shift --> CheckJ
    CheckJ -- Không --> Insert["result[j + 1] = current; i = i + 1"]
    Insert --> CheckI
```

### 4.3. Phân tích số phép so sánh phần tử
Gọi $n$ là số lô trong danh sách ($n \ge 1$). Ta đếm số lần thực hiện phép so sánh khóa `(result[j][2], result[j][0]) > current_key`:

1. **Khi danh sách đã xếp đúng thứ tự (Best case):**
   - Với mỗi `i` từ `1` đến `n - 1`, `result[i - 1]` đã nhỏ hơn hoặc bằng `current`, nên vòng `while` kiểm tra đúng **1 lần** rồi dừng ngay, không dịch chuyển phần tử.
   - Tổng số phép so sánh: **$n - 1$** $\rightarrow$ độ phức tạp **$O(n)$**.
   - Với $n = 3.001$: đúng **$3.000$** phép so sánh.

2. **Khi danh sách gần xếp xong — Bẫy 5 ($3.000$ lô đầu đã xếp theo hạn, thêm $1$ lô lệch ở cuối):**
   - Xét dữ liệu Bẫy 5 (`n = 3.001`, 3.000 lô đầu `L00000..L02999` đã tăng dần từ `"2026-01-01"` trở đi, lô cuối `["L99999", "T", "2026-01-01"]`):
     - Với `2.999` bước đầu (`i = 1 .. 2999`): mỗi bước tốn **1** phép so sánh $\Rightarrow 2.999$ phép so sánh.
     - Với bước cuối (`i = 3000`, `L99999`): so sánh lùi từ vị trí `2999` về `1` (`2.999` lần thỏa mãn và dịch chuyển) rồi so với vị trí `0` (`L00000`, cùng hạn `"2026-01-01"` nhưng `"L00000" < "L99999"` nên dừng) $\Rightarrow 2.999 + 1 = 3.000$ phép so sánh.
   - Tổng số phép so sánh: **$2.999 + 3.000 = 5.999$** (tổng quát với $1$ phần tử lệch ở cuối cần dịch về vị trí $p$: tối đa **$2n - 3$** phép so sánh) $\rightarrow$ độ phức tạp vẫn là **$O(n)$** tuyến tính, chạy trên Python chỉ mất vài mili-giây (đạt xa giới hạn 1 giây).

3. **Khi danh sách xếp ngược hoàn toàn (Worst case):**
   - Với mỗi `i` từ `1` đến `n - 1`, `current` nhỏ hơn toàn bộ `i` phần tử đứng trước nên phải so sánh với cả `i` phần tử (`j` chạy từ `i - 1` xuống `0`, dừng khi `j = -1`).
   - Tổng số phép so sánh:
     $$1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2} \quad \rightarrow \quad O(n^2)$$
   - Với $n = 3.001$: $\frac{3001 \times 3000}{2} = \mathbf{4.501.500}$ phép so sánh (lớn hơn gấp khoảng $750$ lần so với Bẫy 5).
