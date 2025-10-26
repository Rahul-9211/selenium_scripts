from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import ElementClickInterceptedException
import time
import random

def setup_stealth_chrome():
    """Setup Chrome with advanced anti-detection features"""
    chrome_options = Options()
    
    # Remove automation indicators
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Add user agent and language
    chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    chrome_options.add_argument("--lang=en-US")
    
    # Additional stealth options
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--no-sandbox")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Execute stealth scripts
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    return driver

def handle_popups_aggressively(driver):
    """Aggressively handle all popups that might block clicking"""
    print("🔍 Looking for popups to close...")
    
    popup_selectors = [
        # Various popup containers
        'div[role="dialog"]',
        '[data-testid="modal"]',
        '.modal',
        '[class*="modal"]',
        '[class*="popup"]',
        '[class*="dialog"]',
        # Specific Tinder popups
        '[data-testid="addToHomeScreen"]',
        '[data-testid="subscription"]',
        '[data-testid="location"]',
        '[data-testid="notification"]',
        '[data-testid="tutorial"]',
    ]
    
    close_button_selectors = [
        'button[title*="Not Now"]',
        'button[title*="No Thanks"]',
        'button[title*="Back to Tinder"]',
        'button[title*="Close"]',
        'button[aria-label*="Close"]',
        'button:contains("Not Now")',
        'button:contains("No Thanks")',
        'button:contains("Got it")',
        'button:contains("Maybe later")',
        'button:contains("Skip")',
        'button',
    ]
    
    popups_closed = 0
    
    for popup_selector in popup_selectors:
        try:
            popups = driver.find_elements(By.CSS_SELECTOR, popup_selector)
            if popups:
                print(f"✅ Found popup with: {popup_selector}")
                
                # Try to close it with various close buttons
                for close_selector in close_button_selectors:
                    try:
                        close_buttons = driver.find_elements(By.CSS_SELECTOR, close_selector)
                        for close_btn in close_buttons:
                            if close_btn.is_displayed() and close_btn.is_enabled():
                                close_btn.click()
                                print(f"✅ Closed popup using: {close_selector}")
                                popups_closed += 1
                                time.sleep(1.2)
                                break
                    except:
                        continue
        except:
            continue
    
    return popups_closed

def find_and_click_like_button(driver):
    """Find and click the like button with multiple strategies"""
    like_button_selectors = [
        # Based on the HTML you provided
        'button[class*="Bgc($c-ds-background-gamepad-sparks-like-default)"]',
        'button[class*="gamepad-button"]',
        'button[aria-label="Like"]',
        'button[title="Like"]',
        'button span:contains("Like")',
        'button[class*="like"]',
    ]
    
    for selector in like_button_selectors:
        try:
            like_buttons = driver.find_elements(By.CSS_SELECTOR, selector)
            for button in like_buttons:
                if button.is_displayed() and button.is_enabled():
                    print(f"✅ Found like button with: {selector}")
                    
                    # Try multiple click strategies
                    click_strategies = [
                        lambda: button.click(),  # Standard click
                        lambda: driver.execute_script("arguments[0].click();", button),  # JavaScript click
                        lambda: driver.execute_script("arguments[0].dispatchEvent(new MouseEvent('click', {bubbles: true}));", button),  # Mouse event
                    ]
                    
                    for i, click_strategy in enumerate(click_strategies):
                        try:
                            click_strategy()
                            print(f"✅ Click successful with strategy {i+1}")
                            return True
                        except ElementClickInterceptedException:
                            print(f"❌ Click intercepted with strategy {i+1}")
                            # Handle popups and retry
                            handle_popups_aggressively(driver)
                            continue
                        except Exception as e:
                            print(f"❌ Click failed with strategy {i+1}: {e}")
                            continue
                    
                    return False
        except:
            continue
    
    print("❌ No like button found with any selector")
    return False

def find_and_click_dislike_button(driver):
    """Find and click the dislike button"""
    dislike_selectors = [
        'button[class*="Bgc($c-ds-background-gamepad-sparks-nope-default)"]',
        'button[class*="nope"]',
        'button[aria-label="Nope"]',
        'button[title="Nope"]',
        'button span:contains("Nope")',
    ]
    
    for selector in dislike_selectors:
        try:
            buttons = driver.find_elements(By.CSS_SELECTOR, selector)
            for button in buttons:
                if button.is_displayed() and button.is_enabled():
                    print(f"✅ Found dislike button with: {selector}")
                    driver.execute_script("arguments[0].click();", button)
                    return True
        except:
            continue
    
    return False

def debug_current_state(driver):
    """Debug the current page state"""
    print(f"\n🔍 DEBUG:")
    print(f"URL: {driver.current_url}")
    print(f"Title: {driver.title}")
    
    # Check for popups
    popup_indicators = ['div[role="dialog"]', '[data-testid="modal"]', '.modal']
    for indicator in popup_indicators:
        popups = driver.find_elements(By.CSS_SELECTOR, indicator)
        if popups:
            print(f"🚨 POPUP DETECTED: {indicator}")

def auto_swipe_advanced(driver, max_swipes=100):
    """Advanced auto-swipe with better popup handling"""
    swipe_count = 0
    consecutive_errors = 0
    max_consecutive_errors = 3
    
    print("🎯 Starting advanced auto-swiping...")
    
    while swipe_count < max_swipes and consecutive_errors < max_consecutive_errors:
        try:
            # Debug current state
            debug_current_state(driver)
            
            # Aggressively handle popups before each swipe
            popups_closed = handle_popups_aggressively(driver)
            if popups_closed > 0:
                print(f"✅ Closed {popups_closed} popups")
                time.sleep(2)  # Wait for popup to disappear
            
            # Random delay
            delay = random.uniform(0.5, 1.5)
            print(f"⏳ Waiting {delay:.1f} seconds...")
            time.sleep(delay)
            
            # Decide to like or dislike
            if random.random() < 0.8:  # 80% like
                success = find_and_click_like_button(driver)
                action = "RIGHT 👍"
            else:  # 20% dislike
                success = find_and_click_dislike_button(driver)
                action = "LEFT 👎"
            
            if success:
                swipe_count += 1
                consecutive_errors = 0
                print(f"🔄 {swipe_count}: Swiped {action}")
                
                # Wait for next profile to load
                time.sleep(random.uniform(1, 2))
            else:
                consecutive_errors += 1
                print(f"❌ Failed to swipe. Consecutive errors: {consecutive_errors}/{max_consecutive_errors}")
                
                if consecutive_errors >= max_consecutive_errors:
                    print("🚨 Too many consecutive errors. Stopping.")
                    break
                
                print("🔄 Waiting 5 seconds before retry...")
                time.sleep(5)
            
        except Exception as e:
            consecutive_errors += 1
            print(f"❌ Unexpected error: {e}")
            print(f"🔄 Waiting 5 seconds before retry... (Error {consecutive_errors}/{max_consecutive_errors})")
            time.sleep(5)
    
    return swipe_count

def main():
    driver = setup_stealth_chrome()
    
    try:
        print("🌐 Opening Tinder...")
        driver.get('https://tinder.com')
        time.sleep(5)
        
        print("=" * 60)
        print("🔑 MANUAL LOGIN REQUIRED")
        print("1. Click 'Log in'")
        print("2. Click 'Continue with Google'") 
        print("3. Login normally")
        print("4. Complete any tutorials or popups manually")
        print("5. Wait until you see profiles to swipe")
        print("6. Press Enter when ready")
        print("=" * 60)
        
        input("Press Enter AFTER you see profiles to swipe...")
        
        # Start auto-swiping
        total_swipes = auto_swipe_advanced(driver, max_swipes=100)
        
        print(f"\n🎉 Completed {total_swipes} swipes!")
        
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