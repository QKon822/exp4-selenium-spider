from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import csv

driver = webdriver.Edge()

try:
    # 访问百度首页
    driver.get("https://www.baidu.com")
    # 设置隐式等待：最长等待10秒等待页面元素加载
    driver.implicitly_wait(10)

    # 通过ID定位搜索输入框，输入关键词
    search_input = driver.find_element(By.ID, "kw")
    search_input.send_keys("大数据采集与处理")

    # 通过ID定位【百度一下】按钮，模拟点击搜索
    search_btn = driver.find_element(By.ID, "su")
    search_btn.click()

    time.sleep(3)

    # 解析页面，提取搜索结果标题
    result_list = driver.find_elements(By.CSS_SELECTOR, "h3")
    res_data = []
    for item in result_list:
        title = item.text.strip()
        if title:
            res_data.append([title])

    # 数据保存为csv文件
    with open("baidu_result.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["搜索结果标题"])
        writer.writerows(res_data)
    print("✅百度搜索结果保存完成")

    time.sleep(5)

finally:
    # 关闭浏览器，释放全部进程
    driver.quit()
