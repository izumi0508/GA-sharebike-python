import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm

pd.options.display.float_format = '{:,.3f}'.format
df_member = pd.read_csv("member_tripdata.csv")
df_casual = pd.read_csv("casual_tripdata.csv")

#顯示前幾名&百分佔比函數
# def print_counts_with_pct(series, skip=0, top_n=None):
#     counts = series.value_counts()
#     pct = series.value_counts(normalize=True) * 100
    
#     # 計算欄位寬度
#     max_name_len = max(len(str(idx)) for idx in counts.index)
#     max_count_len = max(len(str(c)) for c in counts)
    
#     # 從 skip 之後開始，並限制到 top_n 筆
#     items = counts.index[skip: skip + top_n if top_n else None]
    
#     for idx in items:
#         print(f"{str(idx):<{max_name_len}}  {counts[idx]:>{max_count_len}} 筆  占 {pct[idx]:6.2f}%")
member_pivot = pd.pivot_table(
    df_member[['started_weekday', 'ride_length']],
    values='ride_length',
    index='started_weekday',
    aggfunc=['count', 'mean', 'median', 'std']
)

casual_pivot = pd.pivot_table(
    df_casual[['started_weekday', 'ride_length']],
    values='ride_length',
    index='started_weekday',
    aggfunc=['count', 'mean', 'median', 'std']
)

###############################################################

print("member======================================")
print(member_pivot)
# print(df_member.head())

# print("車種:")
# print_counts_with_pct(df_member['rideable_type'])

# print("星期:")
# print_counts_with_pct(df_member['started_weekday'])

# print("騎乘時間:")
# print(df_member['ride_length'].describe())

# 取出騎乘時間資料 (假設欄位名稱為 ride_length)
# data = df_member['ride_length']

# # 畫直方圖 + KDE
# plt.figure(figsize=(10,6))
# sns.histplot(data, bins=100, kde=True, stat="density", color="skyblue", edgecolor="black")

# # 疊一條常態分布曲線 (用平均數和標準差)
# mu, std = data.mean(), data.std()
# xmin, xmax = plt.xlim()
# x = np.linspace(xmin, xmax, 100)
# p = norm.pdf(x, mu, std)
# plt.plot(x, p, 'r', linewidth=2, label="Normal Distribution")

# # 加上標題
# plt.title("Ride Length Distribution (with Normal Curve)")
# plt.xlabel("Ride Length (minutes)")
# plt.ylabel("Density")
# plt.legend()
# plt.show()

# print("起始區域統計")
# print_counts_with_pct(df_member['start_station_area'], skip=1, top_n=10)

# zero_count = (df_member['ride_distance_km'] == 0).sum()
# total_count = len(df_member)
# percent = zero_count / total_count * 100
# print(f"里程為0: {zero_count} 筆，占 {percent:.2f}%")

###############################################################

print("casual======================================")
print(casual_pivot)
# print(df_casual.head())

# print("車種:")
# print_counts_with_pct(df_casual['rideable_type'])

# print("星期:")
# print_counts_with_pct(df_casual['started_weekday'])

# print("騎乘時間:")
# print(df_casual['ride_length'].describe())

# 取出騎乘時間資料 (假設欄位名稱為 ride_length)
# data = df_casual['ride_length']

# # 畫直方圖 + KDE
# plt.figure(figsize=(10,6))
# sns.histplot(data, bins=100, kde=True, stat="density", color="skyblue", edgecolor="black")

# # 疊一條常態分布曲線 (用平均數和標準差)
# mu, std = data.mean(), data.std()
# xmin, xmax = plt.xlim()
# x = np.linspace(xmin, xmax, 100)
# p = norm.pdf(x, mu, std)
# plt.plot(x, p, 'r', linewidth=2, label="Normal Distribution")

# # 加上標題
# plt.title("Ride Length Distribution (with Normal Curve)")
# plt.xlabel("Ride Length (minutes)")
# plt.ylabel("Density")
# plt.legend()
# plt.show()

# print("起始區域統計")
# print_counts_with_pct(df_casual['start_station_area'], skip=1, top_n=10)

# zero_count = (df_casual['ride_distance_km'] == 0).sum()
# total_count = len(df_casual)
# percent = zero_count / total_count * 100
# print(f"里程為0: {zero_count} 筆，占 {percent:.2f}%

print('=============================================================')
# 設定 Seaborn 風格
sns.set_style(style="whitegrid")

# 將 member 和 casual pivot 轉成長表格方便 Seaborn 繪圖
member_long = member_pivot.reset_index()
member_long['user_type'] = 'Member'
casual_long = casual_pivot.reset_index()
casual_long['user_type'] = 'Casual'

# 合併兩個表
df_long = pd.concat([member_long, casual_long], ignore_index=True)

# 平均與中位數圖
fig, axes = plt.subplots(1, 2, figsize=(16, 5))

# Mean ride length
sns.lineplot(
    data=df_long,
    x='started_weekday',
    y=('mean', 'ride_length'),
    hue='user_type',
    marker='o',
    ax=axes[0]
)
axes[0].set_title("Average Ride Length by Weekday")
axes[0].set_xlabel("Weekday")
axes[0].set_ylabel("Ride Length (minutes)")
axes[0].legend(title='User Type')

# Median ride length
sns.lineplot(
    data=df_long,
    x='started_weekday',
    y=('median', 'ride_length'),
    hue='user_type',
    marker='o',
    ax=axes[1]
)
axes[1].set_title("Median Ride Length by Weekday")
axes[1].set_xlabel("Weekday")
axes[1].set_ylabel("Ride Length (minutes)")
axes[1].legend(title='User Type')

plt.tight_layout()
plt.show()

# Count (usage frequency) bar plot
plt.figure(figsize=(8,5))
sns.barplot(
    data=df_long,
    x='started_weekday',
    y=('count', 'ride_length'),
    hue='user_type'
)
plt.title("Ride Count by Weekday")
plt.xlabel("Weekday")
plt.ylabel("Count")
plt.legend(title='User Type')
plt.show()