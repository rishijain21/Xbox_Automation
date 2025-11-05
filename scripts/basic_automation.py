#!/usr/bin/env python3
"""
Basic Browser Automation - Step by Step
"""

import pyautogui
import time
import random

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

def human_delay(min_sec=0.5, max_sec=2.0):
    """Add human-like delay"""
    delay = random.uniform(min_sec, max_sec)
    print(f"⏱️  Waiting {delay:.1f} seconds...")
    time.sleep(delay)

def open_chrome():
    """Open Chrome using Spotlight (macOS way)"""
    print("🌐 Opening Chrome...")
    
    # Open Spotlight (Cmd + Space)
    pyautogui.hotkey('command', 'space')
    human_delay(1, 2)
    
    # Type Chrome
    pyautogui.write('Google Chrome')
    human_delay(0.5, 1)
    
    # Press Enter
    pyautogui.press('enter')
    human_delay(3, 5)  # Wait for Chrome to load
    
    print("✅ Chrome opened!")

def open_incognito():
    """Open incognito window"""
    print("🔒 Opening incognito window...")
    
    # Cmd + Shift + N for incognito
    pyautogui.hotkey('command', 'shift', 'n')
    human_delay(2, 3)
    
    print("✅ Incognito window opened!")

def navigate_to_url(url):
    """Navigate to a URL"""
    print(f"🔗 Navigating to: {url}")
    
    # Focus address bar (Cmd + L)
    pyautogui.hotkey('command', 'l')
    human_delay(0.5, 1)
    
    # Type URL
    pyautogui.write(url)
    human_delay(0.5, 1)
    
    # Press Enter
    pyautogui.press('enter')
    human_delay(4, 6)  # Wait for page to load
    
    print("✅ Page loaded!")

def main():
    """Main automation function"""
    print("🚀 Starting Basic Browser Automation")
    print("=" * 40)
    print("⚠️  Move mouse to top-left corner to emergency stop")
    
    # Safety countdown
    for i in range(3, 0, -1):
        print(f"Starting in {i} seconds...")
        time.sleep(1)
    
    try:
        # Step 1: Open Chrome
        open_chrome()
        
        # Step 2: Open incognito
        open_incognito()
        
        # Step 3: Navigate to smailpro
        navigate_to_url('https://smailpro.com/temporary-email')
        
        print("\n🎉 Basic automation completed!")
        print("📸 Take a screenshot to verify the page loaded")
        
    except pyautogui.FailSafeException:
        print("❌ Emergency stop activated!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
