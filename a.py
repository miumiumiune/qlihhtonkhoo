import pandas as pd

# Đọc file dữ liệu bẩn
df = pd.read_excel("du_lieu_ton_kho_ban_hang_ban.xlsx")  # đổi tên file nếu cần

# In toàn bộ cột 'Ngày'
print(df['Ngày'])
