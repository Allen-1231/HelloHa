import pandas as pd

# pd.read_csv 的參數：header 決定哪一 row 是欄位名稱, skiprows 指定跳過哪幾 row (索引為從 0 開始)
# header=0: 第 1 row 為欄位名稱, header=None: 指定沒有欄位名稱, 欄位名稱自動變為 0, 1, 2...
df1 = pd.read_csv("job_salary_111.csv", header=0, skiprows=[0, 2]).astype(str)
df2 = pd.read_csv("job_salary_112.csv", header=0, skiprows=[0, 2]).astype(str)
df3 = pd.read_csv("job_salary_113.csv", header=0, skiprows=[0, 2]).astype(str)
df4 = pd.read_csv("job_salary_114.csv", header=0, skiprows=[0, 2]).astype(str)

# year, industry, job_cate, people, salary(July), salary(year)
year = 111 + 1911
industry1 = "電腦程式設計、諮詢及相關服務業"
industry2 = "資訊服務業"
job_cate1 = df1["職業別"][0]
job_cate2 = df1["職業別"][1]
people = df1["統計項目"][0]
salary_month = df1["統計項目"][2]
salary_year = df1["統計項目"][4]

