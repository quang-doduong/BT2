import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt


mat_do = ctrl.Antecedent(np.arange(0, 101, 1), 'mat_do')
khan_cap = ctrl.Antecedent(np.arange(0, 101, 1), 'khan_cap')
tai_trong = ctrl.Antecedent(np.arange(0, 101, 1), 'tai_trong')
giao_thong = ctrl.Antecedent(np.arange(0, 101, 1), 'giao_thong')
loi_nhuan = ctrl.Antecedent(np.arange(0, 101, 1), 'loi_nhuan')

so_luong_don = ctrl.Consequent(np.arange(0, 11, 1), 'so_luong_don')
uu_tien = ctrl.Consequent(np.arange(0, 101, 1), 'uu_tien')

# hàm liên thuộc
for var in [mat_do, khan_cap, tai_trong, giao_thong, loi_nhuan]:
    var['Thap'] = fuzz.trimf(var.universe, [0, 0, 45])
    var['TrungBinh'] = fuzz.trimf(var.universe, [30, 50, 70])
    var['Cao'] = fuzz.trapmf(var.universe, [60, 80, 100, 100])

so_luong_don['It'] = fuzz.trimf(so_luong_don.universe, [0, 0, 4])
so_luong_don['MotSo'] = fuzz.trimf(so_luong_don.universe, [3, 5, 7])
so_luong_don['Nhieu'] = fuzz.trapmf(so_luong_don.universe, [6, 8, 10, 10])

uu_tien['Thap'] = fuzz.trimf(uu_tien.universe, [0, 0, 45])
uu_tien['TrungBinh'] = fuzz.trimf(uu_tien.universe, [35, 50, 75])
uu_tien['Cao'] = fuzz.trapmf(uu_tien.universe, [70, 85, 100, 100])

#luật 
# Nhóm Luật kết hợp đơn hàng
r1 = ctrl.Rule(mat_do['Cao'] & tai_trong['Thap'] & giao_thong['Thap'], so_luong_don['Nhieu'])
r2 = ctrl.Rule(mat_do['TrungBinh'] & giao_thong['Cao'] & khan_cap['TrungBinh'], so_luong_don['MotSo'])
r3 = ctrl.Rule(tai_trong['Cao'] & mat_do['Cao'] & loi_nhuan['Thap'], so_luong_don['MotSo'])
r4 = ctrl.Rule(mat_do['Thap'] & khan_cap['Cao'] & giao_thong['TrungBinh'], so_luong_don['MotSo'])
r5 = ctrl.Rule(loi_nhuan['Cao'] & khan_cap['Cao'] & giao_thong['Cao'], so_luong_don['MotSo'])

# Nhóm Luật ưu tiên giao hàng
r6 = ctrl.Rule(khan_cap['Cao'] & loi_nhuan['Cao'], uu_tien['Cao'])
r7 = ctrl.Rule(khan_cap['TrungBinh'] | giao_thong['TrungBinh'], uu_tien['TrungBinh'])
r8 = ctrl.Rule(khan_cap['Thap'] & mat_do['Cao'] & loi_nhuan['Thap'], uu_tien['Thap'])

# Tạo hệ thống điều khiển
logistics_ctrl = ctrl.ControlSystem([r1, r2, r3, r4, r5, r6, r7, r8])
logistics_sim = ctrl.ControlSystemSimulation(logistics_ctrl)

# nhập thử dữ liệu
logistics_sim.input['mat_do'] = 85 
logistics_sim.input['khan_cap'] = 50 
logistics_sim.input['tai_trong'] = 20 
logistics_sim.input['giao_thong'] = 20 
logistics_sim.input['loi_nhuan'] = 55 

# Thực thi tính toán
logistics_sim.compute()

# In kết quả
print("KẾT QUẢ TỐI ƯU HÓA LOGISTICS:")
print("-" * 30)
print(f"1. Số lượng đơn hàng kết hợp: {logistics_sim.output['so_luong_don']:.1f} đơn")
print(f"2. Mức độ ưu tiên giao hàng: {logistics_sim.output['uu_tien']:.2f}%")

# Vẽ đồ thị
so_luong_don.view(sim=logistics_sim)
uu_tien.view(sim=logistics_sim)
plt.show()