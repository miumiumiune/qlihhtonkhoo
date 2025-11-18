import pandas as pd
import matplotlib.pyplot as plt

# Đọc dữ liệu
df = pd.read_excel("du_lieu_ton_kho_sach.xlsx")

# Chuẩn hóa tên sản phẩm
df["Tên SP"] = df["Tên SP"].str.strip().str.title()

# Gộp sản phẩm trùng tên
df_grouped = df.groupby("Tên SP", as_index=False)["Số lượng tồn"].sum()

# Vẽ scatter plot
plt.figure(figsize=(12,6))
plt.scatter(df_grouped["Tên SP"], df_grouped["Số lượng tồn"], color="#E74C3C", s=100)
plt.xticks(rotation=90)
plt.xlabel("Tên sản phẩm", fontsize=12)
plt.ylabel("Số lượng tồn kho", fontsize=12)
plt.title("Scatter plot tồn kho sản phẩm", fontsize=14, weight='bold')
plt.tight_layout()
plt.show()
