import requests as req
import pandas as pd
import re

url = "https://www.yourator.co/api/v4/jobs"
params = {
    "pagination": "cursor",
    "sort": "most_related",
    "term[]": "Python",
}

response = req.get(url, params=params, timeout=10)

# 從 API 返回的 JSON 數據中提取所需的職缺資訊，並將其存儲在一個 list of dict 中
def get_job_data(data):
    all_data = []
    for i in range(len(data["payload"]["jobs"])):
        job_id = data["payload"]["jobs"][i]["id"]
        job_title = data["payload"]["jobs"][i]["name"]
        salary = data["payload"]["jobs"][i]["salary"]
        skill_demand = data["payload"]["jobs"][i]["tags"]
        city = data["payload"]["jobs"][i]["location"]              
        date = data["payload"]["jobs"][i]["lastActiveAt"]
        one_list = dict(job_id=job_id, job_title=job_title, salary=salary, skill_demand=skill_demand, city=city, date=date)
        all_data.append(one_list)
    return all_data

# 處理薪資欄位，並返回最小值和最大值
def salary_handling(salary):
    text = "".join((salary or "").split()).replace(",", "")
    if text.startswith("面議"):      # 若薪資文字以面議開頭，回傳 (type, min, max) = ("面議", None, None)
        return "面議", None, None

    salary_type = None
    for word in ["月薪", "年薪", "時薪"]:
        if word in text:
            salary_type = word

    numbers = [int(n) for n in re.findall(r"\d+", text)]
    if salary_type is None or not numbers:
        return salary_type, None, None

    salary_min = numbers[0]
    salary_max = numbers[1] if len(numbers) > 1 else None
    return salary_type, salary_min, salary_max

# 去掉多餘空白，空值轉 None
def clean_text(value):
    text = " ".join((value or "").split())
    return text or None

if response.status_code == 200:
    data = response.json()
    all_data = get_job_data(data)
    for job in all_data:
        job["salary_type"], job["salary_min"], job["salary_max"] = salary_handling(job["salary"])
        job["job_title"] = clean_text(job["job_title"])
        job["city"] = clean_text(job["city"])
        job["date"] = clean_text(job["date"])

    df = pd.DataFrame(all_data)

    # 選這兩個欄位轉換 (.astype) 為 Int64 型別，再回傳給原本的 DataFrame
    df[["salary_min", "salary_max"]] = df[["salary_min", "salary_max"]].astype("Int64")
    print(df)
else:
    print(f"請求失敗，狀態碼為：{response.status_code}")

