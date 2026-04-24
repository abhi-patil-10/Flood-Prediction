from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

import time


def get_water_level_data(station_name="Neamatighat"):
    
    URL = "https://smartaxom.nesdr.gov.in/analytics/flood/waterlevelinfo"

    options = webdriver.ChromeOptions()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = None

    try:
        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        wait = WebDriverWait(driver, 60)

        driver.get(URL)

        # Wait for search box
        search_box = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//input[@placeholder='Search']")
            )
        )

        # Search station
        search_box.clear()
        search_box.send_keys(station_name)

        time.sleep(3)

        # Get FULL row
        row = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    f"//div[contains(text(),'{station_name}')]/ancestor::div[@role='row']"
                )
            )
        )

        # Extract cells
        cells = row.find_elements(By.XPATH, ".//div")

        data = []

        for c in cells:
            text = c.text.strip()
            if text:
                data.append(text)

        # Validate structure
        if len(data) >= 17:

            current_level = data[6]
            danger_level = data[8]
            data_time = data[16]

            return current_level, danger_level, data_time

        else:
            print("Row structure not as expected.")
            return None, None, None

    except Exception as e:
        print("Error:", e)
        return None, None, None

    finally:
        if driver:
            time.sleep(2)
            driver.quit()


# Example usage
if __name__ == "__main__":

    current_level, danger_level, time_value = get_water_level_data("Neamatighat")

    print("\nReturned Values:")
    print("Current Level:", current_level)
    print("Data Time:", time_value)
    print("Danger Level:", danger_level)
    print("Ratio:", float(current_level)/float(danger_level) if current_level and danger_level else "N/A")
    