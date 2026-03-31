import numpy as np

# 1. Tạo ma trận điểm
scores = np.array([
    [8.0, 7.5, 8.5, 7.0], [6.5, 6.0, 7.0, 6.5], [9.0, 8.5, 9.0, 8.5],
    [5.0, 5.5, 6.0, 5.5], [7.5, 7.0, 8.0, 7.5], [4.5, 5.0, 5.5, 5.0],
    [8.5, 9.0, 8.0, 9.0], [6.0, 6.5, 6.0, 6.5], [7.0, 7.5, 7.0, 8.0],
    [9.5, 9.0, 9.5, 9.0]
])
print(f"Dữ liệu gốc:\n{scores}")
print(f"Shape: {scores.shape}, Ndim: {scores.ndim}, Dtype: {scores.dtype}")

# 2. Tính điểm tổng kết (Vectorization)
weights = np.array([0.1, 0.2, 0.3, 0.4])
final_score = scores @ weights
print(f"\nĐiểm tổng kết: {final_score}")

# 3. Xếp loại (Hàm tự định nghĩa áp dụng cho mảng)
def categorize(s):
    if s >= 8.5: return 'A'
    if s >= 7.0: return 'B'
    if s >= 5.5: return 'C'
    return 'D'
ranks = np.array([categorize(s) for s in final_score])

# 4. Cao nhất & Thấp nhất
print(f"Cao nhất: {np.max(final_score)}, Thấp nhất: {np.min(final_score)}")

# 5. Lọc sinh viên >= 7.0
print(f"SV có điểm >= 7.0: {final_score[final_score >= 7.0]}")

# 6. Sinh viên có điểm thành phần < 5.0
low_comp_mask = np.any(scores < 5.0, axis=1)
print(f"SV có điểm thành phần < 5: {np.where(low_comp_mask)[0]}")

# 7. Top 3 sinh viên
top3_idx = np.argsort(final_score)[::-1][:3]
print(f"Chỉ số 3 SV đứng đầu: {top3_idx}, Điểm: {final_score[top3_idx]}")

# 8. Chuẩn hóa Z-score cho cột cuối kỳ
final_exam = scores[:, 3]
z_score = (final_exam - np.mean(final_exam)) / np.std(final_exam)
print(f"Z-score điểm cuối kỳ: \n{z_score}")