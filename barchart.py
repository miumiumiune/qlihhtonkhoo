import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("du_lieu_ton_kho_sach.xlsx")

df["Tên SP"] = df["Tên SP"].str.strip().str.title()

df_grouped = df.groupby("Tên SP", as_index=False)["Số lượng tồn"].sum()

top10 = df_grouped.sort_values(by="Số lượng tồn", ascending=False).head(10)

plt.figure(figsize=(10, 6))
bars = plt.barh(top10["Tên SP"], top10["Số lượng tồn"], color="#5DADE2")

for bar in bars:
    plt.text(bar.get_width() + max(top10["Số lượng tồn"])*0.01, 
             bar.get_y() + bar.get_height()/2,
             f'{int(bar.get_width())}', va='center', fontsize=10)

plt.gca().invert_yaxis()

plt.xlabel("Số lượng tồn kho", fontsize=12)
plt.ylabel("Tên sản phẩm", fontsize=12)
plt.title("Top 10 sản phẩm tồn kho nhiều nhất", fontsize=14, weight='bold')

plt.tight_layout()
plt.show()
