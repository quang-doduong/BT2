!pip install scikit-fuzzy
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

#khởi tạo biến
# Biến đầu vào
khoang_cach = ctrl.Antecedent(np.arange(0, 51, 1), 'khoang_cach') # km
luu_luong = ctrl.Antecedent(np.arange(0, 101, 1), 'luu_luong')    # %
nhu_cau = ctrl.Antecedent(np.arange(0, 101, 1), 'nhu_cau')        # %
thoi_tiet = ctrl.Antecedent(np.arange(0, 11, 1), 'thoi_tiet')     # Thang 0-10 (Tốt đến Xấu)

# Biến đầu ra
gia_xe = ctrl.Consequent(np.arange(0, 101, 1), 'gia_xe')          # % (Thang mức giá)

# Xây dựng hàm liên thuộc
# Biến Quảng đường / Ride Distance
khoang_cach['ngan'] = fuzz.trimf(khoang_cach.universe, [0, 0, 3])
khoang_cach['trung_binh'] = fuzz.trimf(khoang_cach.universe, [2, 5, 8])
khoang_cach['xa'] = fuzz.trimf(khoang_cach.universe, [6, 13, 20])       # Trong biến gọi "Dài", nhưng Luật gọi "Xa"
khoang_cach['rat_xa'] = fuzz.trapmf(khoang_cach.universe, [15, 25, 50, 50])

# Biến Tình trạng giao thông / Traffic Condition
luu_luong['thap'] = fuzz.trimf(luu_luong.universe, [0, 0, 30])
luu_luong['trung_binh'] = fuzz.trimf(luu_luong.universe, [20, 45, 70])
luu_luong['cao'] = fuzz.trapmf(luu_luong.universe, [60, 80, 100, 100])

# Biến Mức cầu / Demand Level
nhu_cau['thap'] = fuzz.trimf(nhu_cau.universe, [0, 0, 30])
nhu_cau['trung_binh'] = fuzz.trimf(nhu_cau.universe, [20, 45, 70])
nhu_cau['cao'] = fuzz.trapmf(nhu_cau.universe, [60, 80, 100, 100])

# Biến Điều kiện khí hậu (0: Rất tốt, 10: Rất xấu - Bão lớn)
thoi_tiet['tot'] = fuzz.trimf(thoi_tiet.universe, [0, 0, 4])
thoi_tiet['trung_binh'] = fuzz.trimf(thoi_tiet.universe, [3, 5, 7])
thoi_tiet['xau'] = fuzz.trapmf(thoi_tiet.universe, [6, 10, 10, 10])

# Biến đầu ra: Giá đi xe
gia_xe['thap'] = fuzz.trimf(gia_xe.universe, [0, 0, 30])
gia_xe['trung_binh'] = fuzz.trimf(gia_xe.universe, [20, 50, 80])
gia_xe['cao'] = fuzz.trimf(gia_xe.universe, [60, 80, 100])
gia_xe['rat_cao'] = fuzz.trapmf(gia_xe.universe, [80, 95, 100, 100])

# đinh nghĩa tập mờ
rule1 = ctrl.Rule(khoang_cach['ngan'] & luu_luong['thap'] & nhu_cau['thap'], gia_xe['thap'])
rule2 = ctrl.Rule(khoang_cach['ngan'] & luu_luong['trung_binh'] & nhu_cau['cao'], gia_xe['trung_binh'])
rule3 = ctrl.Rule(khoang_cach['trung_binh'] & luu_luong['cao'] & nhu_cau['cao'], gia_xe['cao'])
rule4 = ctrl.Rule(khoang_cach['xa'] & luu_luong['trung_binh'] & thoi_tiet['tot'], gia_xe['trung_binh'])
rule5 = ctrl.Rule(khoang_cach['xa'] & luu_luong['cao'] & thoi_tiet['xau'], gia_xe['rat_cao'])
rule6 = ctrl.Rule(khoang_cach['rat_xa'] & luu_luong['cao'] & nhu_cau['cao'], gia_xe['rat_cao'])
rule7 = ctrl.Rule(khoang_cach['trung_binh'] & luu_luong['thap'] & nhu_cau['thap'], gia_xe['trung_binh'])
rule8 = ctrl.Rule(khoang_cach['ngan'] & luu_luong['cao'] & thoi_tiet['xau'], gia_xe['cao'])
rule9 = ctrl.Rule(khoang_cach['rat_xa'] & thoi_tiet['xau'], gia_xe['rat_cao'])
rule10 = ctrl.Rule(khoang_cach['trung_binh'] & luu_luong['trung_binh'] & thoi_tiet['trung_binh'], gia_xe['trung_binh'])

# Tạo hệ thống điều khiển
pricing_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9, rule10])
pricing_sim = ctrl.ControlSystemSimulation(pricing_ctrl)

# chạy thử
# Giả sử khách đặt xe với các thông số sau:
# - Đi sân bay khá xa: 18 km
# - Kẹt xe nghiêm trọng: 85%
# - Nhu cầu người đặt xe: Cao 80%
# - Trời đang bão: Mức độ 9/10

pricing_sim.input['khoang_cach'] = 18
pricing_sim.input['luu_luong'] = 85
pricing_sim.input['nhu_cau'] = 80
pricing_sim.input['thoi_tiet'] = 9

# Tính toán
pricing_sim.compute()

# In kết quả
print(f"Mức giá xuất ra của hệ thống (Thang 0-100%): {pricing_sim.output['gia_xe']:.2f}%")

# Vẽ đồ thị hiển thị kết quả quyết định
gia_xe.view(sim=pricing_sim)
plt.show()