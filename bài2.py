express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

express_orders.append("GE104")

express_orders.insert(0, "GE100-FAST")

express_orders[2] = "GE102-UPDATED"

express_orders.remove("GE103-CANCEL")

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# append GE104 thêm đơn hàng mới vào cuối danh sách
# insert0, "GE100-FAST" chèn đơn hỏa tốc vào đầu danh sách
# Sau khi insert, các phần tử cũ bị đẩy sang phải nên GE102-wrong nằm ở index 2
# express_orders2 = GE102-UPDATED dùng để cập nhật mã đơn hàng đúng vị trí
# remove GE103-CANCEL xóa đơn hàng bị khách hủy theo giá trị.
# pop(0) lấy phần tử đầu tiên ra khỏi danh sách và lưu vào current_orde