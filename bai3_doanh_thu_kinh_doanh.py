import numpy as np
sales = np.array([
    [120, 150, 130, 140, 160], [125, 145, 128, 142, 158],
    [130, 155, 135, 150, 162], [135, 160, 140, 152, 168],
    [140, 165, 145, 155, 170], [138, 162, 142, 153, 169],
    [145, 170, 150, 160, 175]
])

# 1, 2, 3. Tổng hợp
daily_total = sales.sum(axis=1)
product_mean = sales.mean(axis=0)
best_product = np.argmax(sales.sum(axis=0))

# 4 & 5. Điều chỉnh doanh thu
new_sales = sales.astype(float).copy()
new_sales[:, [1, 4]] *= 1.08
print(f"Tăng trưởng doanh thu toàn cửa hàng: {((new_sales.sum() / sales.sum()) - 1) * 100:.2f}%")

# 7. Độ ổn định (STD thấp nhất)
stable_prod_idx = np.argmin(sales.std(axis=0))
print(f"Sản phẩm ổn định nhất là Sản phẩm {stable_prod_idx + 1}")