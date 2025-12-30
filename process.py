import pandas as pd
import numpy as np

pd.options.display.float_format = '{:,.3f}'.format

#顯示前幾名&百分佔比函數
def print_counts_with_pct(series, skip=0, top_n=None):
    counts = series.value_counts()
    pct = series.value_counts(normalize=True) * 100
    
    # 計算欄位寬度
    max_name_len = max(len(str(idx)) for idx in counts.index)
    max_count_len = max(len(str(c)) for c in counts)
    
    # 從 skip 之後開始，並限制到 top_n 筆
    items = counts.index[skip: skip + top_n if top_n else None]
    
    for idx in items:
        print(f"{str(idx):<{max_name_len}}  {counts[idx]:>{max_count_len}} 筆  占 {pct[idx]:6.2f}%")

df = pd.read_csv("merged_tripdata.csv")
print("已載入資料!")

print("各欄位缺失值數量:")
print(df.isnull().sum())  # 各欄位缺失值數量  
print("重複資料:")
print(df.duplicated().sum()) #檢查重複資料
print("檢查經緯度值:")
invalid_lat = df[(df['start_lat'] < -90) | (df['start_lat'] > 90) | (df['end_lat'] < -90) | (df['end_lat'] > 90)]
invalid_lon = df[(df['start_lng'] < -180) | (df['start_lng'] > 180) | (df['end_lng'] < -180) | (df['end_lng'] > 180)]
print("經度:")
print(invalid_lat)
print("緯度:")
print(invalid_lon)

df = df.dropna(subset=['end_lat', 'end_lng'])
print("已處理缺失值!")

df['start_station_area'] = df['start_station_name'].fillna('').str.split('&').str[0].str.strip()
df['end_station_area'] = df['end_station_name'].fillna('').str.split('&').str[0].str.strip()
print("已增加區域!")

#return to datetime type
df['started_at'] = pd.to_datetime(df['started_at'])
df['ended_at'] = pd.to_datetime(df['ended_at'])
print("已整理日期格式!")

#add weekday col
df['started_weekday'] = df['started_at'].dt.weekday + 1
print("已添加星期!")

# 計算騎乘時間（分）
df['ride_length'] = (df['ended_at'] - df['started_at']).dt.total_seconds()/60
print("已計算騎乘時間(分鐘)!")

df.drop(df[df['ride_length'] < 0].index, inplace=True)
print("已處理時間錯誤值!")

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0  # 地球半徑，公里
    phi1 = np.radians(lat1)
    phi2 = np.radians(lat2)
    delta_phi = np.radians(lat2 - lat1)
    delta_lambda = np.radians(lon2 - lon1)

    a = np.sin(delta_phi / 2) ** 2 + np.cos(phi1) * np.cos(phi2) * np.sin(delta_lambda / 2) ** 2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))

    return R * c

df['ride_distance_km'] = df.apply(
    lambda row: haversine(row['start_lat'], row['start_lng'], row['end_lat'], row['end_lng']), axis=1)
print("已計算完里程數!")

print("欄位名稱:")
print(df.columns)         # 欄位名稱  
print("每個欄位資料型態:")
print(df.dtypes)          # 每個欄位資料型態  
print("包含欄位數、非空值數量、型態:")
print(df.info())          # 包含欄位數、非空值數量、型態  
print("前幾筆資料:")
print(df.head())          # 前幾筆資料  
print("基本統計量:")
print(df.describe())      # 基本統計量  

print("檢查日及時間格式是否正確:(無法解析的時間會變NaT)")
print(pd.to_datetime(df['started_at'], errors='coerce').isnull().sum())  # 無法解析的時間會變NaT

print("會員比數")
print_counts_with_pct(df['member_casual'])
print("車型統計")
print_counts_with_pct(df['rideable_type'])
print("起始區域統計")
print_counts_with_pct(df['start_station_area'], skip=1, top_n=10)

#split casual and member
df_member = df[df['member_casual'] == 'member']
df_casual = df[df['member_casual'] == 'casual']
print("已將會員與遊客分開!")

df_member.to_csv("member_tripdata.csv", index=False)
df_casual.to_csv("casual_tripdata.csv", index=False)
print("已儲存成csv!")

