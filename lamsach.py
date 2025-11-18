import pandas as pd
from datetime import datetime

# 1. Đọc dữ liệu
df = pd.read_excel("du_lieu_ton_kho_ban_hang_ban.xlsx")

# 2. Chuẩn hóa Tên SP
df["Tên SP"] = df["Tên SP"].astype(str).str.strip().str.lower()
chuan_ten = {
    "chuối laba": "Chuối Laba",
    "dầu ăn tường an": "Dầu Ăn Tường An",
    "sữa chua vinamilk": "Sữa Chua Vinamilk",
    "xoài cát hòa lộc": "Xoài Cát Hòa Lộc",
    "táo mỹ": "Táo Mỹ",
    "dầu gội pantene": "Dầu Gội Pantene",
    "nước suối lavie": "Nước Suối Lavie",
    "nước xả downy": "Nước Xả Downy",
    "khăn giấy pulppy": "Khăn Giấy Pulppy",
    "thịt heo ba chỉ": "Thịt Heo Ba Chỉ",
    "thịt bò úc": "Thịt Bò Úc",
    "cafe g7": "Cafe G7",
    "bánh chocopie": "Bánh Chocopie",
    "bột giặt omo": "Bột Giặt Omo",
    "bánh mì sandwich": "Bánh Mì Sandwich",
    "cá nục tươi": "Cá Nục Tươi",
    "cam sành": "Cam Sành",
    "gạo st25": "Gạo ST25",
    "trứng gà cp": "Trứng Gà CP",
    "sữa tươi vinamilk": "Sữa Tươi Vinamilk",
    "phô mai con bò cười": "Phô Mai Con Bò Cười"
}
df["Tên SP"] = df["Tên SP"].apply(lambda x: chuan_ten.get(x, x.title()))

# 3. Loại bỏ dòng thiếu Mã SP hoặc Tên SP
df = df.dropna(subset=["Mã SP", "Tên SP"])
df = df[df["Mã SP"].astype(str).str.strip() != ""]

# 4. Chuẩn hóa Số lượng tồn, Giá nhập, Doanh thu
df["Số lượng tồn"] = pd.to_numeric(df["Số lượng tồn"], errors="coerce")
df["Giá nhập"] = pd.to_numeric(df["Giá nhập"], errors="coerce")
df["Doanh thu"] = pd.to_numeric(df["Doanh thu"], errors="coerce")

# 5. Loại bỏ dòng không hợp lệ
df = df[(df["Số lượng tồn"] > 0) & (df["Giá nhập"] > 0) & (df["Doanh thu"] >= 0)]

# 6. Chuẩn hóa ngày - sửa để giữ cả các ngày kiểu 10/1/2025
def chuan_hoa_ngay(x):
    if pd.isna(x): 
        return None
    x = str(x).replace("-", "/")  # thay - bằng /
    formats = ["%Y/%m/%d", "%d/%m/%Y", "%d/%m/%y", "%m/%d/%Y"]
    for fmt in formats:
        try:
            return datetime.strptime(x, fmt).strftime("%Y-%m-%d")
        except:
            continue
    return None

df["Ngày"] = pd.to_datetime(df["Ngày"], errors="coerce").dt.strftime("%Y-%m-%d")
df = df.dropna(subset=["Ngày"])

# 7. Xóa các dòng trùng hệt nhau
df = df.drop_duplicates(keep="last")

# 8. Xuất file sạch
df.to_excel("du_lieu_ton_kho_sach.xlsx", index=False)
print("✅ Đã làm sạch dữ liệu, giữ cả dữ liệu tháng 10!")
