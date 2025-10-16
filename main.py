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
    username = f"euee50{mid_num}17"
    driver.get('https://result.ethernet.edu.et/usernamepage')

    try:
        username_input = driver.find_element(By.ID, 'username')
        username_input.clear()
        username_input.send_keys(username)
        submit_btn = driver.find_element(By.TAG_NAME, 'button')
        submit_btn.click()

        # Wait for up to 10 seconds for the result page
        try:
            WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, "//p[text()='Exam Topic']/following::p[1]"))
            )
        except Exception:
            pass  # Proceed anyway; will result in N/A if no result found

        # Extract department
        try:
            dept_elem = driver.find_element(By.XPATH, "//p[text()='Exam Topic']/following::p[1]")
            department = dept_elem.text
        except Exception:
            department = "N/A"

        # Extract score
        try:
            score_elem = driver.find_element(By.XPATH, "//td//div[contains(@class, 'font-medium') and contains(text(), '%')]")
            score = score_elem.text
        except Exception:
            score = "N/A"

        results.append([username, department, score])
        print(f"Fetched: {username} | {department} | {score}")

    except Exception as e:
        print(f"Error ({username}):", e)
        results.append([username, "N/A", "N/A"])
        continue

# Save to CSV
with open('results.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Username', 'Department', 'Score'])
    writer.writerows(results)

print("Done! Results saved to results.csv")
driver.quit()
