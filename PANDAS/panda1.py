import pandas as pd

df=pd.read_csv("marks.csv")

sorted_names=df.sort_values(by="marks")["Name"]
print(sorted_names)

print(df["Marks"].mean())