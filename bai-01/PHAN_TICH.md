# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |không |Chuỗi danh sách liên kết (VP001 -> VP002 -> ... -> None) và Đang chờ: <n> khách | |
|2 |str |Lấy số: số mới là VP + số lượt đã cấp (không dùng lại số cũ). |Gọi hết khách Lấy node cuối cùng phải đưa cả head và tail về None; sau đó lấy số vẫn đúng |
|3 | |Mời khách số <id> đến quầy|Hàng trống remove_first báo IndexError("danh sách rỗng, không có phần tử để lấy"); chương trình không dừng |
|4 |str |VPxxx đang ở vị trí <pos>, còn <pos - 1> khách phía trước.|Nhập sai Số thứ tự gõ thường, sai dạng, không có trong hàng; menu sai: đúng thông báo của đề |  
|5 |str |Khách số VPxxx đã rời hàng chờ. |Nhập sai Số thứ tự gõ thường, sai dạng, không có trong hàng; menu sai: đúng thông báo của đề |
|6 | |Thoát | |

## 2. Luồng chương trình
- vào vòng lặp hiện menu
- chọn chức năng mong muốn
    + 1: chạy show_menu
    + 2: chạy take_ticket
    + 3: chạy call_next      
    + 4: chạy position
    + 5: chạy leave
    + 6: Thoát vòng lặp
    + trường hợp khác: in lỗi, hiện lựa chọn nhập lại
## 3. Sơ đồ head, tail sau từng thao tác

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| remove_first() | Danh sách rỗng | head = None, tail = None, size = 0 | Không đổi; ném ngoại lệ IndexError("danh sách rỗng, không có phần tử để lấy") |
| remove_first() | Danh sách có 1 node | head = VP001, tail = VP001, size = 1 | head = None, tail = None, size = 0; trả về "VP001" |
| remove_first() | Danh sách có >= 2 node | head = VP001 -> VP002 ... tail = VP004 | head = VP002 ... tail = VP004, size giảm 1; trả về "VP001" |
| remove(ticket) | Danh sách rỗng | head = None, tail = None, size = 0 | Không đổi; trả về False |
| remove(ticket) | Có 1 node và trùng khớp | head = VP001, tail = VP001, size = 1 | head = None, tail = None, size = 0; trả về True |
| remove(ticket) | Trùng head (>= 2 node) | head = VP001 -> VP002 ... tail = VP004 | head = VP002 ... tail = VP004, size giảm 1; trả về True |
| remove(ticket) | Trùng tail (>= 2 node) | head = VP001 ... VP003 -> tail = VP004 | VP003.next = None, tail = VP003, size giảm 1; trả về True |
| remove(ticket) | Trùng node ở giữa | head = VP001 -> VP002 -> VP003 | VP001.next = VP003, size giảm 1; trả về True |
| remove(ticket) | Không có trong danh sách | head = VP001 -> VP002 -> None | Không đổi; trả về False |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last() / issue_ticket() | O(1) | Có sẵn con trỏ tail trỏ tới node cuối nên chèn trực tiếp vào cuối danh sách mà không cần duyệt từ head. |
| remove_first() | O(1) | Lấy giá trị tại head và cập nhật head = head.next trong thời gian hằng số, không phải dịch chuyển toàn bộ phần tử phía sau như list.pop(0). |
| find_position(ticket) | O(n) | Phải duyệt tuần tự từng node từ head đến tối đa cuối danh sách (n node) để đếm vị trí của ticket. |
| remove(ticket) | O(n) | Đạt O(1) nếu xóa ngay tại head, nhưng tốn O(n) trong trường hợp trung bình và xấu nhất vì phải duyệt tìm node liền trước (prev) để nối lại liên kết hoặc lùi con trỏ tail. |
| to_text() | O(n) | Phải duyệt qua toàn bộ n node từ head đến None để ghép thành chuỗi hiển thị hàng chờ. |
