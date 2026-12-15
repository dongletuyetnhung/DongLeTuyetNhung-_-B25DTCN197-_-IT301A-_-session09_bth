
Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Trường Vũ  Mã sinh viên: B25DTCN138

Quyết định: giữ (đúng ở mọi trường hợp biên, giữ nguyên), sửa (giữ cách làm của AI, thêm hoặc thay vài dòng), loại bỏ (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test test_em_ em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.
| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| remove_all | Xóa nhiều mã trùng nhau liên tiếp ở cuối; xóa hết mọi node; kiểm tra head, tail, size | test_em_remove_all_cap_nhat_tail_khi_xoa_node_cuoi, test_em_remove_all_cap_nhat_tail_khi_xoa_mot_node_cuoi, test_em_remove_all_xoa_het | Test xóa các node trùng liên tiếp đỏ: cần xóa 3 nhưng chỉ nhận 2. Test xóa một node cuối cũng đỏ với AttributeError: 'NoneType' object has no attribute 'next'. Nguyên nhân: con trỏ prev vẫn tiến lên sau khi xóa node, có thể bỏ qua node trùng kế tiếp hoặc thành None; đồng thời không cập nhật tail. Test xóa hết vẫn xanh. | sửa | Chỉ cho prev tiến lên khi không xóa node; nếu node bị xóa là tail thì gán tail = prev. | Cả ba test đều xanh; tail và size đúng. |
| count_with_prefix | Bảng có tất cả phần tử cùng prefix; không có phần tử khớp; kiểm tra bảng không bị thay đổi | test_em_count_with_prefix_khong_co_ket_qua_va_tat_ca_khop | Xanh ngay từ bản AI. Hàm đếm đúng cả trường hợp 0 kết quả và tất cả phần tử khớp. | giữ | Không phát hiện dòng gây lỗi; duyệt từng node, kiểm tra startswith(prefix) và tăng biến đếm. | Test xanh, bảng tin và size không thay đổi. |
| oldest | Bảng rỗng; bảng chỉ có một node | test_em_oldest_bang_tin_rong, test_em_oldest_mot_node | Test bảng rỗng đỏ với AttributeError: 'NoneType' object has no attribute 'value'. Bản AI truy cập board.tail.value khi tail là None. Test một node xanh. | sửa | Kiểm tra board.tail is None trước; nếu đúng thì trả về None, nếu không thì trả board.tail.value. | Cả hai test đều xanh. |
Kết quả cuối cùng của python -m pytest -q test_ai_bang_tin.py: 10 passed.
Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:
Vì 4 test có sẵn chưa bao phủ trường hợp xóa các node trùng nhau liền kề ở cuối danh sách và trường hợp gọi oldest() khi bảng tin rỗng. Do đó, các lỗi về con trỏ prev, tail và truy cập None chưa bị phát hiện.
Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:
- Câu lệnh: “Hãy đọc các file bảng tin và test được cung cấp, tìm trường hợp biên làm ba hàm AI viết sai, bổ sung test có tên bắt đầu bằng test_em_, sửa lỗi và chạy lại pytest. Giữ nguyên các chú thích và cấu trúc có sẵn.”
- Chỗ không đồng ý và bằng chứng: Bản AI ban đầu không xử lý đúng các node trùng nhau liền kề trong remove_all, không cập nhật tail khi xóa node cuối và không xử lý bảng tin rỗng trong oldest. Các test mới đã phát hiện lỗi trên bản ban đầu; sau khi sửa, toàn bộ 10 test đều xanh.
