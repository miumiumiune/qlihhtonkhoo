import pandas as pd

df = pd.read_excel("biendoidulieu.xlsx")  

# Chuyển cột 'Tên SP' từ chuỗi thành list nếu cần
# Nếu trong file Excel là dạng list như bạn gửi, có thể dùng eval
df['Tên SP'] = df['Tên SP'].apply(eval)

# Tạo danh sách tất cả sản phẩm duy nhất
all_items = sorted({item for sublist in df['Tên SP'] for item in sublist})

onehot_df = pd.DataFrame(0, index=df.index, columns=all_items)

for idx, items in enumerate(df['Tên SP']):
    unique_items = list(set(items))  
    onehot_df.loc[idx, unique_items] = 1

onehot_df.insert(0, 'Mã KH', df['Mã KH'])

onehot_df.to_excel("tapgiaodichonehot.xlsx", index=False)

print("One-hot encoding hoàn tất!")
