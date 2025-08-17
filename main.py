from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import time

url="https://ozh.github.io/cookieclicker/"

# keep Chrome browser open after program finishes.
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(url)
# incase the website takes time to load.
time.sleep(3)

cookie=driver.find_element(By.ID,value="bigCookie")
all_products=driver.find_element(By.ID, value="products")

#Tracking time
timeout = time.time() + 5
time_over=time.time()+ 60*5
is_game=True
while is_game:
    # running the game until 5 minutes.
    if time.time() > time_over:
        print("\nGame Over\n")
        # printing the cookies per sec value.
        print(f'{driver.find_element(By.ID, value="cookies").text.split("cookies")[1].strip()} cookies baked.')
        driver.quit()
        is_game=False
    else:
        cookie.click()
        # check upgrades every 5 seconds.
        if time.time()>timeout:
            timeout=time.time()+5
            # check for available upgrades.
            try :available_upgrades=all_products.find_elements(By.CSS_SELECTOR, value=".enabled .content")
            except NoSuchElementException:
                pass
            else:
                # check if upgrades are available and then proceed.
                if len(available_upgrades)>0:
                    #getting cookie count.
                    cookie_count = int(driver.find_element(By.ID, value="cookies").text.split("cookies")[0].strip())
                    #getting a list of all upgrade prices.
                    prices=[int(item.find_element(By.CLASS_NAME, value="price").text) for item in available_upgrades]
                    # getting hold of the expensive upgrade.
                    expensive_upgrade=available_upgrades[prices.index(max(prices))]
                    # checking if cookies are enough for the upgrade and then proceed.
                    if cookie_count>max(prices):
                        # getting the upgrade count.
                        try: upgrade_count=f"{expensive_upgrade.text.split()[0]} + {int(expensive_upgrade.text.split()[2])+1}"
                        except IndexError:
                            upgrade_count=f"{expensive_upgrade.text.split()[0]} + 1 "
                            print(f"Upgrading {upgrade_count}")
                        else:
                            print(f"Upgrading {upgrade_count}")
                        #clicking on the expensive upgrade.
                        expensive_upgrade.click()