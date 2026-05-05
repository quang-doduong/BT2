import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Khởi tạo biến
# Đầu vào (Antecedents)
xep_hang = ctrl.Antecedent(np.arange(0, 5.1, 0.1), 'Xếp hạng cửa hàng')          # Thang 0-5 sao
khoi_luong = ctrl.Antecedent(np.arange(0, 101, 1), 'Khối lượng bán hàng')        # Thang 0-100%
bien_loi_nhuan = ctrl.Antecedent(np.arange(0, 101, 1), 'Biên lợi nhuận')         # Thang 0-100%
su_kien = ctrl.Antecedent(np.arange(0, 11, 1), 'Sự kiện theo mùa')               # Thang 0-10 (Mức độ sự kiện)
doi_thu = ctrl.Antecedent(np.arange(0, 101, 1), 'Chiết khấu của đối thủ')        # Thang 0-100%

# Đầu ra (Consequent)
chiet_khau = ctrl.Consequent(np.arange(0, 101, 1), 'Tỷ lệ chiết khấu')           # Phần trăm %

# Xây dựng hàm liên thuộc
# 1. Đánh giá cửa hàng (Dưới 4.0: Thấp | 4.0 - 4.5: TB | Trên 4.5: Cao)
xep_hang['Thấp'] = fuzz.trapmf(xep_hang.universe, [0, 0, 3.8, 4.0])
xep_hang['Trung bình'] = fuzz.trimf(xep_hang.universe, [3.9, 4.25, 4.6])
xep_hang['Cao'] = fuzz.trapmf(xep_hang.universe, [4.5, 4.6, 5.0, 5.0])

# 2. Khối lượng bán hàng (Ước lượng %: Thấp -> Ít, Trung bình -> Ổn định, Cao -> Lớn)
khoi_luong['Thấp'] = fuzz.trimf(khoi_luong.universe, [0, 0, 40])
khoi_luong['Trung bình'] = fuzz.trimf(khoi_luong.universe, [30, 50, 70])
khoi_luong['Cao'] = fuzz.trapmf(khoi_luong.universe, [60, 80, 100, 100])

# 3. Biên lợi nhuận
bien_loi_nhuan['Thấp'] = fuzz.trimf(bien_loi_nhuan.universe, [0, 0, 30])
bien_loi_nhuan['Trung bình'] = fuzz.trimf(bien_loi_nhuan.universe, [20, 50, 80])
bien_loi_nhuan['Cao'] = fuzz.trapmf(bien_loi_nhuan.universe, [70, 90, 100, 100])

# 4. Sự kiện theo mùa
su_kien['Không có'] = fuzz.trimf(su_kien.universe, [0, 0, 3])
su_kien['Trung bình'] = fuzz.trimf(su_kien.universe, [2, 5, 8])
su_kien['Cao'] = fuzz.trapmf(su_kien.universe, [7, 9, 10, 10])

# 5. Giảm giá của đối thủ cạnh tranh
doi_thu['Thấp'] = fuzz.trimf(doi_thu.universe, [0, 0, 30])
doi_thu['Trung bình'] = fuzz.trimf(doi_thu.universe, [20, 50, 80])
doi_thu['Cao'] = fuzz.trapmf(doi_thu.universe, [70, 90, 100, 100])

# --- BIẾN ĐẦU RA ---
# Tỷ lệ phần trăm chiết khấu theo đúng khung của sách (Trang 89)
chiet_khau['Rất thấp'] = fuzz.trimf(chiet_khau.universe, [0, 0, 5])
chiet_khau['Thấp'] = fuzz.trimf(chiet_khau.universe, [5, 7.5, 10])
chiet_khau['Trung bình'] = fuzz.trimf(chiet_khau.universe, [10, 15, 20])
chiet_khau['Cao'] = fuzz.trimf(chiet_khau.universe, [20, 30, 40])
chiet_khau['Rất cao'] = fuzz.trapmf(chiet_khau.universe, [40, 55, 70, 70])

# thiết lập quy tắc giống trong sách
rule1 = ctrl.Rule(xep_hang['Cao'] & khoi_luong['Cao'] & bien_loi_nhuan['Cao'], chiet_khau['Rất thấp'])
rule2 = ctrl.Rule(xep_hang['Thấp'] & khoi_luong['Thấp'] & bien_loi_nhuan['Cao'], chiet_khau['Cao'])
rule3 = ctrl.Rule(su_kien['Cao'] & doi_thu['Cao'], chiet_khau['Rất cao'])
rule4 = ctrl.Rule(xep_hang['Trung bình'] & khoi_luong['Trung bình'] & bien_loi_nhuan['Trung bình'], chiet_khau['Trung bình'])
rule5 = ctrl.Rule(doi_thu['Thấp'] & bien_loi_nhuan['Thấp'] & khoi_luong['Cao'], chiet_khau['Rất thấp'])
rule6 = ctrl.Rule(xep_hang['Thấp'] & su_kien['Không có'], chiet_khau['Trung bình'])
rule7 = ctrl.Rule(khoi_luong['Thấp'] & bien_loi_nhuan['Thấp'], chiet_khau['Rất thấp'])

# Khởi tạo hệ thống
chiet_khau_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7])
chiet_khau_sim = ctrl.ControlSystemSimulation(chiet_khau_ctrl)

# Chạy thử
# Truyền dữ liệu vào hệ thống:
chiet_khau_sim.input['Xếp hạng cửa hàng'] = 4.3           # Trung bình
chiet_khau_sim.input['Khối lượng bán hàng'] = 50          # Trung bình (Khoảng 50%)
chiet_khau_sim.input['Biên lợi nhuận'] = 20               # Thấp
chiet_khau_sim.input['Sự kiện theo mùa'] = 9              # Cao (Sự kiện lớn)
chiet_khau_sim.input['Chiết khấu của đối thủ'] = 85       # Cao (Giảm giá mạnh)

# Thực thi suy diễn mờ
chiet_khau_sim.compute()

# In kết quả
print("TÌNH HUỐNG CỬA HÀNG (Trang 90):")
print("- Xếp hạng = 4.3 (Trung bình)")
print("- Khối lượng = Trung bình")
print("- Biên lợi nhuận = Thấp")
print("- Sự kiện = Cao")
print("- Đối thủ = Cao")
print("-" * 40)
print(f"=> QUYẾT ĐỊNH CHIẾT KHẤU LÀ: {chiet_khau_sim.output['Tỷ lệ chiết khấu']:.2f}%")

# Vẽ đồ thị hiển thị kết quả
chiet_khau.view(sim=chiet_khau_sim)
plt.show()