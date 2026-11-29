from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

driver = webdriver.Edge()

all_school = []
try:
    driver.get("https://www.shanghairanking.cn/rankings/bcur/2025")
    driver.implicitly_wait(10)

    for page in range(3):
        print(f"正在抓取第 {page+1} 页")
        tr_items = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        for tr in tr_items:
            td_list = tr.find_elements(By.TAG_NAME, "td")
            if len(td_list) >= 4:
                rank = td_list[0].text.strip()
                school_name = td_list[1].text.strip()
                province = td_list[2].text.strip()
                score = td_list[3].text.strip()
                all_school.append([rank, school_name, province, score])

        next_btn = driver.find_element(By.CSS_SELECTOR, "li.ant-pagination-next button")
        next_btn.click()
        time.sleep(2)

    with open("university_rank.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["排名", "学校名称", "省市", "总分"])
        writer.writerows(all_school)
    print(f"✅抓取完成，一共 {len(all_school)} 条学校数据")

    time.sleep(4)

finally:
    driver.quit()
