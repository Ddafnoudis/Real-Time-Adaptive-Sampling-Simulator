# Import the Selenium WebDriver module - this is the main module that controls the browser
from selenium import webdriver
# Import By - this module provides different ways to find elements on the page
# Examples: By.ID, By.CLASS_NAME, By.CSS_SELECTOR, By.XPATH, By.TAG_NAME
from selenium.webdriver.common.by import By
# Import WebDriverWait - this creates a "waiter" object that will pause execution
from selenium.webdriver.support.ui import WebDriverWait
# Import expected_conditions -  pre-built conditions 
from selenium.webdriver.support import expected_conditions as EC
import time

# Define the URL
URL = "https://42basepairs.com/browse/s3/ont-open-data/modbase-validation_2024.10/subset"
BASE_URL = "https://42basepairs.com/download/s3/ont-open-data/modbase-validation_2024.10/subset"


def ont_pod5_weblinks():
    # Setup Chrome driver
    driver = webdriver.Chrome() # type: ignore
    # Get the url
    driver.get(URL)
    # Request information
    title = driver.title
    print(f"More information:\n{title}", "\n\n")

    # Wait to load
    wait = WebDriverWait(driver, 10)

    # Wait for tbody to have content
    try:
        # Wait for any tr element inside tbody
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "tbody tr")))
        print("Table loaded successfully")
    except:
        print("Waiting longer...")
        time.sleep(5)

    # Find all rows
    # Define the tbody that has inside the tr id elements
    tbody = driver.find_element(By.TAG_NAME, "tbody")


    # TAG_NAME because tr is a tag
    rows = tbody.find_elements(By.TAG_NAME, "tr")

    print(f"Found {len(rows)} rows")

    # Define an empty pod5 urls list 
    pod5_urls = []

    # Iterate over the links of the elements(.pod5 links)
    for row in rows:
        # Get the row ID (which is the filename link)
        row_id = row.get_attribute("id")
        print(f"Row ids\n\n{row_id}")

        # Check if the files have the .pod5 file format
        if row_id and row_id.endswith('.pod5'):
            print(f"\nFound: {row_id}")
            
            # Construct the download url
            download_url = f"{BASE_URL}/{row_id}"
            
            # Append urls in a .txt file format
            pod5_urls.append(download_url)
            # Print the urls
            print(f"  Download URL: {download_url}")

    # Save URLs to urls.txt file
    with open('subset_raw_data/urls.txt', 'w') as f:
        for download_url in pod5_urls:
            # One line for each link
            f.write(download_url + '\n')

    print(f"\n Saved {len(pod5_urls)} download URLs to urls.txt")

    driver.quit()

    return pod5_urls

if __name__=="__main__":
    ont_pod5_weblinks()
