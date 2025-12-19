from selenium import webdriver
import undetected_chromedriver as uc
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import csv
import datetime

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
options = webdriver.ChromeOptions()
options.add_argument(f"--user-agent={USER_AGENT}")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--disable-extensions")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--blink-settings=imagesEnabled=false")
options.page_load_strategy = "eager"
service = uc.Chrome(driver_executable_path=ChromeDriverManager().install())
driver = uc.Chrome(options=options, service=service)
wait = WebDriverWait(driver, 10)

def getting_info(pages, category):
    output = []
    category = category.strip().replace(" ", "+")
    for i in range(1, pages + 1):
        print(f"Parsing page №{i}...")
        driver.get(f"https://www.ebay.com/sch/i.html?_nkw={category}&_sacat=0&_from=R40&_pgn={i}")
        wait.until(EC.visibility_of_all_elements_located(("xpath", "//li[contains(@class, 's-card')]")))
        elements = driver.find_elements("xpath", "//li[contains(@class, 's-card')]")
        for element in elements:
            title = element.find_element("xpath", ".//span[@class='su-styled-text primary default']").text
            if title == "":
                continue

            try:
                price = element.find_element("xpath", ".//span[contains(@class, 's-card__price')]").text
            except:
                price = "N/A"

            try:
                condition = element.find_element("xpath", ".//span[contains(@class, 'secondary')]").text
            except:
                condition = "N/A"

            try:
                attribute = element.find_element("xpath", "(.//span[contains(@class, 'large') and contains(@class, 'secondary')])[1]").text
            except:
                attribute = "N/A"

            try:
                shipping = element.find_element("xpath", "(.//span[contains(@class, 'large') and contains(@class, 'secondary')])[2]").text
            except:
                shipping = "N/A"

            try:
                location = element.find_element("xpath", "(.//span[contains(@class, 'large') and contains(@class, 'secondary')])[3]").text
            except:
                location = "N/A"

            try:
                user = element.find_element("xpath", ".//div[@class='su-card-container__attributes__secondary']/div/span[1]").text
            except:
                user = "N/A"

            try:
                reviews = element.find_element("xpath", ".//div[@class='su-card-container__attributes__secondary']/div/span[2]").text
            except:
                reviews = "N/A"

            try:
                link = element.find_element("xpath", ".//a[@class='s-card__link']").get_attribute("href")
            except:
                link = "N/A"

            try:
                additional_info = element.find_element("xpath", ".//span[contains(@class, 'negative')]").text + ", " + element.find_element("xpath", ".//span[contains(@class, 'bold')]").text
            except:
                additional_info = "..."

            output.append({
                "Title": title,
                "Price": price,
                "Condition": condition,
                "Attribute": attribute,
                "Shipping": shipping,
                "Location": location,
                "User": user,
                "Reviews": reviews,
                "Additional": additional_info,
                "Link": link
            })
    return output

def saving_info(info):
    filename = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fieldnames = ["Title", "Price", "Condition", "Attribute", "Shipping", "Location", "User", "Reviews", "Additional", "Link"]
    with open(f"{filename}.csv", "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(info)

def parser():
    category = input("Please enter the category you want to parse: ")
    pagenation = int(input("How many pages would you like to parse?: "))
    info = getting_info(pagenation, category)
    saving_info(info)
    print("Parsing complete!")

parser()
driver.close()