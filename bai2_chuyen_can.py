import numpy as np
attendance = np.array([
    [1,1,1,1,1,1,1,1], [1,1,0,1,1,0,1,1], [1,0,0,1,1,1,0,1],
    [1,1,1,1,0,1,1,1], [0,1,1,0,1,1,1,0], [1,1,1,1,1,1,0,1],
    [1,0,1,0,1,0,1,0], [1,1,1,1,1,1,1,0], [0,0,1,1,0,1,1,1],
    [1,1,1,0,1,1,1,1], [1,1,0,0,1,0,1,1], [1,1,1,1,1,0,1,1]
])

# 1 & 2. Tổng buổi và tỉ lệ %
present_count = attendance.sum(axis=1)
rate = (present_count / 8) * 100

# 3. Cảnh báo < 75%
warning_idx = np.where(rate < 75)[0]

# 4. Buổi vắng nhiều nhất
absent_by_session = (attendance == 0).sum(axis=0)
worst_session = np.argmax(absent_by_session) + 1 # +1 để ra số buổi thực tế

# 5. Đi học đầy đủ
full_attn = np.where(np.all(attendance == 1, axis=1))[0]

# 6. Vắng 2 buổi liên tiếp
two_absent_row = np.where(np.any((attendance[:, :-1] == 0) & (attendance[:, 1:] == 0), axis=1))[0]

print(f"Tỉ lệ chuyên cần: {rate}")
print(f"SV bị cảnh báo (ID): {warning_idx}")
print(f"Buổi học vắng nhiều nhất: Buổi {worst_session}")
print(f"SV vắng 2 buổi liên tiếp: {two_absent_row}")