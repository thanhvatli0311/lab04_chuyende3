import numpy as np
stock = np.array([35, 8, 12, 5, 40, 18, 7, 22, 9, 15])
min_stock = np.array([20, 15, 15, 10, 25, 20, 12, 18, 12, 15])
price = np.array([30, 25, 28, 22, 35, 20, 18, 24, 19, 21])

# Xử lý
need_import = np.maximum(min_stock - stock, 0)
status = np.where(stock < min_stock, "Thiếu hàng", "Đủ hàng")
total_cost = (need_import * price).sum()

# Giới hạn nhập tối đa 20
limited_need = np.clip(need_import, 0, 20)
limited_total_cost = (limited_need * price).sum()

print(f"Trạng thái kho: {status}")
print(f"Tổng chi phí dự kiến ban đầu: {total_cost}")
print(f"Tổng chi phí sau khi giới hạn (max 20): {limited_total_cost}")