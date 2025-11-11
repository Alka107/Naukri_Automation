from selenium import webdriver
import shutil

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

sys.stdout.reconfigure(line_buffering=True)

# --- USER CONFIG ---
EMAIL = "ranialka107@gmail.com"
PASSWORD = "Alka@12345"
RESUME_PATH = "/Users/alkarani/Desktop/Alka.pdf"


# Verify resume file exists
if not os.path.exists(RESUME_PATH):
    print(f"❌ Resume file not found at: {RESUME_PATH}")
    exit(1)

os.environ["WDM_LOCAL"] = "1"
os.environ["WDM_CACHE_DIR"] = r"/Users/alkarani/wdm"

# --- SETUP DRIVER ---
options = webdriver.ChromeOptions()
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

#options.add_argument("--headless=new")  # disable temporarily
options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
#options.add_argument("user-data-dir=/Users/alkarani/Library/Application Support/Google/Chrome")
profile_path = "/Users/alkarani/Desktop/chrome_temp_profile"
shutil.rmtree(profile_path, ignore_errors=True)
options.add_argument(f"user-data-dir={profile_path}")
options.add_argument("user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

wait = WebDriverWait(driver, 15)

try:
    print("🚀 Opening Naukri login page...")
    driver.get("https://www.naukri.com/nlogin/login")
    
    # Wait for page to load completely
    time.sleep(5)
    driver.refresh()  # reloads to bypass “Access Denied”
    time.sleep(3)
    
    # Try different possible selectors for email field
    email_selectors = [
        "usernameField",
        "emailid", 
        "input[placeholder*='Email']",
        "input[type='email']",
        "#usernameField"
    ]
    
    email_element = None
    for selector in email_selectors:
        try:
            if selector.startswith('#') or selector.startswith('['):
                email_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
            else:
                email_element = wait.until(EC.presence_of_element_located((By.ID, selector)))
            print(f"✅ Found email field with selector: {selector}")
            break
        except:
            continue
    
    if not email_element:
        print("❌ Could not find email input field")
        print("Current page title:", driver.title)
        print("Current URL:", driver.current_url)
        driver.quit()
        exit(1)
    
    # Try different selectors for password field
    password_selectors = [
        "passwordField",
        "pwd1",
        "input[placeholder*='Password']",
        "input[type='password']",
        "#passwordField"
    ]
    
    password_element = None
    for selector in password_selectors:
        try:
            if selector.startswith('#') or selector.startswith('['):
                password_element = driver.find_element(By.CSS_SELECTOR, selector)
            else:
                password_element = driver.find_element(By.ID, selector)
            print(f"✅ Found password field with selector: {selector}")
            break
        except:
            continue
    
    if not password_element:
        print("❌ Could not find password input field")
        driver.quit()
        exit(1)
    
    # Fill in credentials
    print("📝 Entering credentials...")
    email_element.clear()
    email_element.send_keys(EMAIL)
    
    password_element.clear()
    password_element.send_keys(PASSWORD)
    
    # Try different selectors for login button
    login_selectors = [
        "//button[contains(text(),'Login')]",
        "//input[@type='submit']",
        "//button[@type='submit']",
        "#loginButton",
        ".loginButton"
    ]
    
    login_element = None
    for selector in login_selectors:
        try:
            if selector.startswith('//'):
                login_element = driver.find_element(By.XPATH, selector)
            elif selector.startswith('#'):
                login_element = driver.find_element(By.ID, selector[1:])
            elif selector.startswith('.'):
                login_element = driver.find_element(By.CLASS_NAME, selector[1:])
            print(f"✅ Found login button with selector: {selector}")
            break
        except:
            continue
    
    if not login_element:
        print("❌ Could not find login button")
        driver.quit()
        exit(1)
    
    # Click login
    print("🔐 Logging in...")
    login_element.click()
    
    # Wait for login to complete
    time.sleep(8)
    
    # Check if login was successful
    if "nlogin" in driver.current_url:
        print("❌ Login failed - still on login page")
        print("Current URL:", driver.current_url)
        driver.quit()
        exit(1)
    
    print("✅ Login successful!")
    print("🏠 Navigating to profile page...")
    
    # Navigate to profile page
    driver.get("https://www.naukri.com/mnjuser/profile")
    time.sleep(5)
    
    # Try to find resume upload button
    upload_selectors = [
        "attachCV",
        "input[type='file']",
        "#attachCV",
        "//input[@id='attachCV']"
    ]
    
    upload_element = None
    for selector in upload_selectors:
        try:
            if selector.startswith('//'):
                upload_element = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
            elif selector.startswith('#'):
                upload_element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
            else:
                upload_element = wait.until(EC.presence_of_element_located((By.ID, selector)))
            print(f"✅ Found upload button with selector: {selector}")
            break
        except:
            continue
    
    if not upload_element:
        print("❌ Could not find resume upload button")
        print("Current page title:", driver.title)
        print("Current URL:", driver.current_url)
        driver.quit()
        exit(1)
    
    # Upload resume
    print("📄 Uploading resume...")
    upload_element.send_keys(RESUME_PATH)
    
    time.sleep(3)
    print("✅ Resume uploaded successfully!")

except Exception as e:
    print("❌ Error:", str(e))
    print("Current page title:", driver.title if driver else "Driver not initialized")
    print("Current URL:", driver.current_url if driver else "Driver not initialized")
    
    # Take screenshot for debugging
    try:
        driver.save_screenshot("error_screenshot.png")
        print("📸 Screenshot saved as error_screenshot.png")
    except:
        pass

finally:
    if 'driver' in locals():
        driver.quit()