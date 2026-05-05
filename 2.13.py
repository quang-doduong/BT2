import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt


nhu_cau_sp = ctrl.Antecedent(np.arange(0, 101, 1), 'nhu_cau_sp')
ap_luc_gia = ctrl.Antecedent(np.arange(0, 101, 1), 'ap_luc_gia')
uy_tin = ctrl.Antecedent(np.arange(0, 5.1, 0.1), 'uy_tin')
bien_loi_nhuan = ctrl.Antecedent(np.arange(0, 101, 1), 'bien_loi_nhuan')
nhu_cau_mua = ctrl.Antecedent(np.arange(0, 11, 1), 'nhu_cau_mua')

chiet_khau = ctrl.Consequent(np.arange(0, 101, 1), 'chiet_khau')


# Định nghĩa các tập mờ cho biến đầu vào
nhu_cau_sp['Thap'] = fuzz.trimf(nhu_cau_sp.universe, [0, 0, 40])
nhu_cau_sp['TrungBinh'] = fuzz.trimf(nhu_cau_sp.universe, [20, 50, 80])
nhu_cau_sp['Cao'] = fuzz.trapmf(nhu_cau_sp.universe, [60, 80, 100, 100])

ap_luc_gia['Thap'] = fuzz.trimf(ap_luc_gia.universe, [0, 0, 40])
ap_luc_gia['TrungBinh'] = fuzz.trimf(ap_luc_gia.universe, [20, 50, 80])
ap_luc_gia['Cao'] = fuzz.trapmf(ap_luc_gia.universe, [60, 80, 100, 100])

uy_tin['Thap'] = fuzz.trapmf(uy_tin.universe, [0, 0, 3.8, 4.0])
uy_tin['TrungBinh'] = fuzz.trimf(uy_tin.universe, [3.9, 4.25, 4.6])
uy_tin['Cao'] = fuzz.trapmf(uy_tin.universe, [4.5, 4.6, 5.0, 5.0])

bien_loi_nhuan['Thap'] = fuzz.trimf(bien_loi_nhuan.universe, [0, 0, 40])
bien_loi_nhuan['TrungBinh'] = fuzz.trimf(bien_loi_nhuan.universe, [20, 50, 80])
bien_loi_nhuan['Cao'] = fuzz.trapmf(bien_loi_nhuan.universe, [60, 80, 100, 100])

nhu_cau_mua['Khong'] = fuzz.trimf(nhu_cau_mua.universe, [0, 0, 3])
nhu_cau_mua['TrungBinh'] = fuzz.trimf(nhu_cau_mua.universe, [2, 5, 8])
nhu_cau_mua['Cao'] = fuzz.trapmf(nhu_cau_mua.universe, [7, 9, 10, 10])

# Định nghĩa các tập mờ cho biến đầu ra (Chiết khấu)
chiet_khau['RatThap'] = fuzz.trimf(chiet_khau.universe, [0, 0, 5])
chiet_khau['Thap'] = fuzz.trimf(chiet_khau.universe, [5, 7.5, 10])
chiet_khau['TrungBinh'] = fuzz.trimf(chiet_khau.universe, [10, 15, 20])
chiet_khau['Cao'] = fuzz.trimf(chiet_khau.universe, [20, 30, 40])
chiet_khau['RatCao'] = fuzz.trapmf(chiet_khau.universe, [40, 55, 70, 70])

rule1 = ctrl.Rule(nhu_cau_sp['Cao'] & ap_luc_gia['Thap'] & bien_loi_nhuan['Thap'], chiet_khau['RatThap'])
rule2 = ctrl.Rule(nhu_cau_sp['Thap'] & ap_luc_gia['Cao'] & bien_loi_nhuan['Cao'], chiet_khau['Cao'])
rule3 = ctrl.Rule(uy_tin['Cao'] & bien_loi_nhuan['TrungBinh'] & nhu_cau_mua['Cao'], chiet_khau['TrungBinh'])
rule4 = ctrl.Rule(ap_luc_gia['Cao'] & nhu_cau_mua['Cao'] & bien_loi_nhuan['Cao'], chiet_khau['RatCao'])
rule5 = ctrl.Rule(uy_tin['Thap'] & nhu_cau_sp['TrungBinh'] & bien_loi_nhuan['Thap'], chiet_khau['TrungBinh'])
rule6 = ctrl.Rule(nhu_cau_sp['Cao'] & nhu_cau_mua['Khong'] & ap_luc_gia['Thap'], chiet_khau['RatThap'])
rule7 = ctrl.Rule(bien_loi_nhuan['Cao'] & ap_luc_gia['TrungBinh'] & nhu_cau_mua['TrungBinh'], chiet_khau['TrungBinh'])

# Khởi tạo hệ thống điều khiển
chiet_khau_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7])
chiet_khau_sim = ctrl.ControlSystemSimulation(chiet_khau_ctrl)


chiet_khau_sim.input['nhu_cau_sp'] = 85
chiet_khau_sim.input['ap_luc_gia'] = 80 # Changed from 50 to 80 to activate rule4
chiet_khau_sim.input['uy_tin'] = 4.2
chiet_khau_sim.input['bien_loi_nhuan'] = 75
chiet_khau_sim.input['nhu_cau_mua'] = 9

# Tính toán kết quả
chiet_khau_sim.compute()

# Hiển thị kết quả bằng tên biến đã được đăng ký
output_value = chiet_khau_sim.output['chiet_khau']

print("KẾT QUẢ TÌNH HUỐNG 2.13:")
print("-" * 30)
print(f"Mức chiết khấu đề xuất: {output_value:.2f}%")

# Vẽ đồ thị
chiet_khau.view(sim=chiet_khau_sim)
plt.show()