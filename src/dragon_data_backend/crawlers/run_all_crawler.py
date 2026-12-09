import pandas as pd

import crawler_yourator
import crawler_ipas
import crawler_trend

def main():
    y_jobs, y_skills = crawler_yourator.main()
    i_jobs, i_skills = crawler_ipas.main()
    trend = crawler_trend.main()
    jobs = pd.concat([y_jobs, i_jobs], ignore_index=True)
    skills = pd.concat([y_skills, i_skills], ignore_index=True)
    skills = skills[["job_id", "skill_demand"]]   # 只留下要匯入資料庫 skills 表的欄位

    # return jobs, skills, trend
    print(skills)

if __name__ == "__main__":
    main()

