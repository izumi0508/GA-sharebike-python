import pandas as pd
import glob

#Grab CSV
all_files = glob.glob("*-divvy-tripdata.csv")

#Merged all files
df_list = [pd.read_csv(file) for file in all_files]
merged_df = pd.concat(df_list, ignore_index=True)

#Output to CSV
merged_df.to_csv("merged_tripdata.csv", index=False)

print("Files all merged!")
