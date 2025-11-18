import pandas as pd
from itertools import combinations

dulieu = pd.read_excel("tapgiaodichonehot.xlsx")  

nguong_sup = 0.02   
nguong_conf = 0.3   

khach_hang = dulieu["Mã KH"].tolist()
san_pham = dulieu.columns.tolist()[1:]  

tong_khach_hang = len(khach_hang)

dem_san_pham = {}
for sp in san_pham:
    dem_san_pham[sp] = dulieu[sp].sum()

luat = []
print("Các cặp sản phẩm và support:")
for sp1, sp2 in combinations(san_pham, 2):
    so_lan = ((dulieu[sp1] == 1) & (dulieu[sp2] == 1)).sum()
    sup = so_lan / tong_khach_hang
    print(f"{sp1} + {sp2} | support = {sup:.3f}")
    if sup >= nguong_sup:
        conf = so_lan / dem_san_pham[sp1] if dem_san_pham[sp1] > 0 else 0
        if conf >= nguong_conf:
            luat.append((sp1, sp2, sup, conf))

print("\nLuật tìm được (Support >= {:.2f}, Confidence >= {:.2f}):".format(nguong_sup, nguong_conf))
for sp1, sp2, sup, conf in luat:
    print(f"{sp1} -> {sp2} | support = {sup:.3f} | confidence = {conf:.3f}")

print("\nTổng số luật tìm được:", len(luat))

# ----- Xuất luật ra file Excel -----
df_luat = pd.DataFrame(luat, columns=["Sản phẩm A", "Sản phẩm B", "Support", "Confidence"])
df_luat.to_excel("luat_hop_le.xlsx", index=False)
print("✅ Các luật hợp lệ đã được xuất ra file 'luat_hop_le.xlsx'")
