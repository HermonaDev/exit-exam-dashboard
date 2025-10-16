from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv

service = Service('E:/Desktop/ethiopian-exit-exam-scraper/chromedriver.exe')
driver = webdriver.Chrome(service=service)

results = []
start_mid = 9657
end_mid = 10514

for mid_num in range(start_mid, end_mid + 1):
    middle = f"{mid_num:05d}"                  # Always 5 digits
    username = f"euee5{middle}17"
    driver.get('https://result.ethernet.edu.et/usernamepage')

    try:
        username_input = driver.find_element(By.ID, 'username')
        username_input.clear()
        username_input.send_keys(username)
        submit_btn = driver.find_element(By.TAG_NAME, 'button')
        submit_btn.click()

        try:
            WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, "//p[text()='Exam Topic']/following::p[1]"))
            )
        except Exception:
            pass

        # Extract Full Name
        try:
            name_elem = driver.find_element(By.XPATH, "//p[text()='Full Name']/following::p[1]")
            name = name_elem.text
        except Exception:
            name = "N/A"

        # Extract Department
        try:
            dept_elem = driver.find_element(By.XPATH, "//p[text()='Exam Topic']/following::p[1]")
            department = dept_elem.text
        except Exception:
            department = "N/A"

        # Extract Score
        try:
            score_elem = driver.find_element(By.XPATH, "//td//div[contains(@class, 'font-medium') and contains(text(), '%')]")
            score = score_elem.text
        except Exception:
            score = "N/A"

        results.append([username, name, department, score])
        print(f"Fetched: {username} | {name} | {department} | {score}")

    except Exception as e:
        print(f"Error ({username}):", e)
        results.append([username, "N/A", "N/A", "N/A"])
        continue

# Write CSV including NAME
with open('results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Username', 'Full Name', 'Department', 'Score'])
    writer.writerows(results)

print("Done! Results saved to results.csv")
driver.quit()
