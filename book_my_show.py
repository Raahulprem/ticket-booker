from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import requests
import sys
import logging

def count_google_reply_to_email(ads_id):
    # URLs for the Ads Power API
    
    open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
    close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"
    print(ads_id)
    
    # Start the browser session
    resp = requests.get(open_url).json()
    if resp["code"] != 0:
        print(resp["msg"])
        print("Please check ads_id")
        sys.exit()

    chrome_driver = resp["data"]["webdriver"]
    service = Service(executable_path=chrome_driver)
    logging.debug(f"Opening the browser for passing mail {ads_id}")
    
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    wait = WebDriverWait(driver, 20)  # Increase the timeout if necessary

    try:
        # Open the target URL
        # driver.get("https://in.bookmyshow.com/events/prateek-kuhad-silhouettes-tour-bengaluru/ET00401643")
        
        not_booking_btn = True
        
        
        
        
        # Loop to refresh the page and check for buttons
        while not_booking_btn:  # Adjust the range for the number of retries
            time.sleep(2)  # Wait for the page to load
            driver.get("https://in.bookmyshow.com/events/coldplay-music-of-the-spheres-world-tour/ET00412065/booking-step/datetime") 
            print("enter")
            try: 
                # Wait until the element identified by XPath is clickable, then click it
                xpath_element = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, '//div[@id="app"]/div/div/div[3]/div/div/div[4]/div[2]/div/ul/li'))
                )
                xpath_element.click()

                # Wait until the element identified by ID is clickable, then click it
                continue_button = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.ID, 'booking-continue-button'))
                )
                continue_button.click()
                # Check if the element with id=lbHeaderH2 has the text "Ticket Sales Are Yet to Begin"
                header_element = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, 'lbHeaderH2'))
                )

                # Verify if the header contains the expected text
                if "Ticket Sales Are Yet to Begin" in header_element.text:
                    print("The page says 'Ticket Sales Are Yet to Begin'. Continuing the process...")
                    # Continue with further steps here if the condition is met
                else:
                    print("The text is not present. Stopping the process.")
                    not_booking_btn = False
            except Exception:
                print("Book button not found, checking for coming soon button.")

                try:
                    # Check for the "coming soon" button
                    coming_soon_button = driver.find_element(By.ID, "synopsis-coming-soon-button")
                    print("Coming soon button found, refreshing the page.")
                    driver.refresh()  # Refresh the page if "coming soon" button is found
                except Exception:
                    print("Neither button found, refreshing the page.")
                    driver.refresh()  # Refresh if neither button is found
        # Attempt to click the second ticket category button
        # print("enter second step")
        # try:
        #     ticket_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.style__TicketCategoryCardWrapper-sc-q3g70i-0:nth-child(2) .style__ButtonText-sc-q3g70i-12')))
        #     ticket_button.click()
        #     print("Clicked on the second ticket category button.")
        # except Exception as e:
        #     logging.error(f"Failed to click the ticket button: {e}")
        
        # print("enter third step")
        # # Click the SVG element four times
        # for _ in range(4):
        #     try:
        #         svg_element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, '.sc-q3g70i-13:nth-child(3) > svg')))
        #         svg_element.click()  # Click the SVG element
        #         print("Clicked on the SVG element.")
        #         time.sleep(1)  # Optional sleep between clicks
        #     except Exception as e:
        #         logging.error(f"Failed to click the SVG element: {e}")
        
        # print("enter 4th step")
        # # Click the final element using XPath
        # try:
        #     final_element = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@id='super-container']/div[2]/div[4]/div[2]/div/div[2]")))
        #     final_element.click()  # Click the final element
        #     print("Clicked on the final element.")
        # except Exception as e:
        #     logging.error(f"Failed to click the final element: {e}")

        # print("Max retries reached, no action taken.")
        return False  # No button action taken after retries

    finally:
        # Close the browser
        time.sleep(5)
        # driver.quit()
        # requests.get(close_url)

count_google_reply_to_email("kmqr31h")