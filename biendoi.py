import pandas as pd

# 1. Đọc dữ liệu đã làm sạch
df = pd.read_excel("du_lieu_ton_kho_sach.xlsx")

# 2. Gom sản phẩm theo khách hàng
# Nếu muốn phân theo ngày, có thể dùng: df.groupby(['Mã KH','Ngày'])
transaction_df = df.groupby('Mã KH')['Tên SP'].apply(list).reset_index()

# 3. Lưu kết quả ra file Excel
transaction_df.to_excel("biendoidulieu.xlsx", index=False)

# 4. Kiểm tra kết quả
print(transaction_df.head())
