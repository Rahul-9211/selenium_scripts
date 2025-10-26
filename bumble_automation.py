from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import random

def setup_stealth_chrome():
    """Setup Chrome with advanced anti-detection features"""
    chrome_options = Options()
    
    # Remove automation indicators
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Execute stealth scripts
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    return driver

def debug_bumble_page(driver):
    """Debug what's on the Bumble page"""
    print(f"\n🔍 DEBUG BUMBLE PAGE:")
    print(f"URL: {driver.current_url}")
    print(f"Title: {driver.title}")
    
    # Check for various elements
    elements_to_check = {
        'Like Button': [
            'div[data-qa-role="encounters-action-like"]',
            'div[aria-label="Like"]',
            'div.encounters-action--like',
            'button[data-qa-role="encounters-action-like"]',
            'button[aria-label="Like"]',
        ],
        'Dislike Button': [
            'div[data-qa-role="encounters-action-dislike"]',
            'div[aria-label="Nope"]', 
            'div.encounters-action--dislike',
            'button[data-qa-role="encounters-action-dislike"]',
            'button[aria-label="Nope"]',
        ],
        'Profile Cards': [
            '[data-qa-role="encounters-card"]',
            '.encounters-card',
            '.profile-card',
        ],
        'Popups': [
            'div[role="dialog"]',
            '.modal',
            '[data-testid="modal"]',
        ]
    }
    
    for element_name, selectors in elements_to_check.items():
        found = False
        for selector in selectors:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    print(f"✅ {element_name}: FOUND with '{selector}' ({len(elements)} elements)")
                    found = True
                    break
            except:
                continue
        if not found:
            print(f"❌ {element_name}: NOT FOUND")
    
    print("---")

def simple_bumble_swipe(driver):
    """Simple Bumble swipe test"""
    print("🎯 Testing Bumble swipe...")
    
    # Try multiple selector strategies
    selectors_to_try = [
        'div[data-qa-role="encounters-action-like"]',
        'div.encounters-action--like',
        'div[aria-label="Like"]',
        'button[data-qa-role="encounters-action-like"]',
        'button.encounters-action--like',
    ]
    
    for selector in selectors_to_try:
        try:
            print(f"Trying selector: {selector}")
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            print(f"Found {len(elements)} elements")
            
            for i, element in enumerate(elements):
                print(f"Element {i}: displayed={element.is_displayed()}, enabled={element.is_enabled()}")
                
                if element.is_displayed() and element.is_enabled():
                    print(f"✅ Clicking element {i} with selector: {selector}")
                    
                    # Try different click methods
                    try:
                        element.click()
                        print("✅ Click successful with .click()")
                        return True
                    except:
                        try:
                            driver.execute_script("arguments[0].click();", element)
                            print("✅ Click successful with JavaScript")
                            return True
                        except Exception as e:
                            print(f"❌ JavaScript click failed: {e}")
            
        except Exception as e:
            print(f"❌ Selector failed: {selector} - {e}")
    
    return False

def main():
    driver = setup_stealth_chrome()
    
    try:
        print("🌐 Opening Bumble...")
        driver.get('https://bumble.com')
        driver.maximize_window()
        time.sleep(5)
        
        print("=" * 60)
        print("🔑 MANUAL LOGIN REQUIRED")
        print("1. Login to Bumble manually")
        print("2. Get to the main swiping screen")
        print("3. Press Enter when ready")
        print("=" * 60)
        
        input("Press Enter AFTER you're on the main Bumble swiping screen...")
        
        # Debug the page first
        debug_bumble_page(driver)
        
        # Test simple swipe
        print("\n🧪 Testing single swipe...")
        if simple_bumble_swipe(driver):
            print("✅ First swipe successful! Starting auto-swipe...")
            time.sleep(2)
            
            # Continue with more swipes
            swipe_count = 1
            while swipe_count < 1000:
                if simple_bumble_swipe(driver):
                    swipe_count += 1
                    print(f"🔄 {swipe_count}/1000 swipes completed")
                    time.sleep(1.2)  # 1.2 second delay
                else:
                    print("❌ Failed to swipe, stopping...")
                    break
                    
            print(f"\n🎉 Completed {swipe_count} swipes!")
        else:
            print("❌ Initial swipe test failed")
        
    except KeyboardInterrupt:
        print("\n⏹️ Script stopped by user")
    except Exception as e:
        print(f"💥 Unexpected error: {e}")
    finally:
        input("\nPress Enter to close browser...")
        driver.quit()
        print("👋 Browser closed")

if __name__ == "__main__":
    main()