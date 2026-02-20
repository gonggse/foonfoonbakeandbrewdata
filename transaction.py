import pandas as pd
import os

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.max_colwidth", None)
pd.set_option("display.width", None)

file_list = os.listdir("transactions_data")

df = pd.read_csv(f"transactions_data/{file_list[0]}")
print(df.columns)

print(df)
