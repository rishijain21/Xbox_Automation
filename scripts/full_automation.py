#!/usr/bin/env python3
"""
Complete Xbox Automation - End to End
Opens browser, creates email, navigates to Xbox
"""

import pyautogui
import time
import random
import pyperclip

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

def human_delay(min_sec=0.5, max_sec=2.0):
    """Add human-like delay"""
    delay = random.uniform(min_sec, max_sec)
    print(f"⏱️  Waiting {delay:.1f} seconds...")
    time.sleep(delay)

def take_screenshot(name):
    """Take a screenshot for debugging"""
    screenshot = pyautogui.screenshot()
    filename = f"debug_screenshots/{name}_{int(time.time())}.png"
    screenshot.save(filename)
    print(f"📸 Screenshot saved: {filename}")
    return filename

def open_browser():
    """Open Chrome and navigate to smailpro"""
    print("🌐 Opening Chrome and navigating to SmailPro...")
    
    # Open Spotlight (Cmd + Space)
    pyautogui.hotkey('command', 'space')
    human_delay(1, 2)
    
    # Type Chrome
    pyautogui.write('Google Chrome')
    human_delay(0.5, 1)
    
    # Press Enter
    pyautogui.press('enter')
    human_delay(3, 5)  # Wait for Chrome to load
    
    # Open incognito window
    pyautogui.hotkey('command', 'shift', 'n')
    human_delay(2, 3)
    
    # Navigate to smailpro
    pyautogui.hotkey('command', 'l')
    human_delay(0.5, 1)
    pyautogui.write('https://smailpro.com/temporary-email')
    human_delay(0.5, 1)
    pyautogui.press('enter')
    human_delay(4, 6)  # Wait for page to load
    
    print("✅ Browser opened and page loaded!")

def interactive_click(element_name):
    """Interactive clicking helper"""
    print(f"\n🎯 Finding {element_name}")
    print("=" * 30)
    
    # Take screenshot
    take_screenshot(f"looking_for_{element_name}")
    
    print(f"👀 Please locate the '{element_name}' button/element on the page")
    print("🖱️  Move your mouse over it and press Enter")
    
    input(f"Press Enter when mouse is over '{element_name}'...")
    
    # Get current mouse position and click
    x, y = pyautogui.position()
    print(f"🎯 Clicking at: ({x}, {y})")
    
    pyautogui.click(x, y)
    human_delay(1, 2)
    
    take_screenshot(f"after_{element_name}_click")
    
    # Confirm it worked
    worked = input(f"Did clicking '{element_name}' work? (y/n): ").lower()
    return worked == 'y'

def create_temp_email():
    """Create temporary email on smailpro"""
    print("\n📧 CREATING TEMPORARY EMAIL")
    print("=" * 40)
    
    # Step 1: Click Create button
    if not interactive_click("Create"):
        print("❌ Failed to click Create button")
        return None
    
    human_delay(2, 3)
    
    # Step 2: Click Generate button
    if not interactive_click("Generate"):
        print("❌ Failed to click Generate button")
        return None
    
    human_delay(3, 5)
    
    # Step 3: Copy the generated email
    print("\n📋 COPYING EMAIL")
    print("=" * 20)
    take_screenshot("email_generated")
    
    print("👀 Look for the generated Gmail address (ending with @gmail.com)")
    print("📝 Select the email address and copy it (Cmd+C)")
    input("Press Enter after copying the email...")
    
    try:
        email = pyperclip.paste().strip()
        print(f"📧 Copied: {email}")
        
        if "@gmail.com" in email:
            print("✅ Valid Gmail address!")
            return email
        else:
            print("⚠️  Not a Gmail address. Please try again.")
            return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def navigate_to_xbox():
    """Navigate to Xbox in new tab"""
    print("\n🎮 NAVIGATING TO XBOX")
    print("=" * 25)
    
    # Open new tab
    pyautogui.hotkey('command', 't')
    human_delay(1, 2)
    
    # Navigate to Xbox
    pyautogui.write('https://www.xbox.com/en-us/play')
    human_delay(0.5, 1)
    pyautogui.press('enter')
    human_delay(5, 7)
    
    print("✅ Navigated to Xbox!")

def xbox_signup(email):
    """Start Xbox signup process"""
    print(f"\n🎮 XBOX SIGNUP WITH: {email}")
    print("=" * 40)
    
    take_screenshot("xbox_page_loaded")
    
    # Step 1: Find and click Sign In
    if not interactive_click("Sign In"):
        print("❌ Failed to click Sign In")
        return False
    
    human_delay(3, 5)
    
    # Step 2: Find and click Create Account
    if not interactive_click("Create Account"):
        print("❌ Failed to click Create Account")
        return False
    
    human_delay(2, 4)
    
    # Step 3: Enter email
    print(f"\n📧 ENTERING EMAIL: {email}")
    pyautogui.write(email)
    human_delay(1, 2)
    pyautogui.press('enter')
    human_delay(4, 6)
    
    print("✅ Email entered! Should be waiting for OTP now.")
    return True

def get_otp():
    """Get OTP from email"""
    print("\n📱 GETTING OTP FROM EMAIL")
    print("=" * 30)
    
    # Switch back to first tab (smailpro)
    pyautogui.hotkey('command', '1')
    human_delay(2, 3)
    
    # Refresh page
    pyautogui.hotkey('command', 'r')
    human_delay(4, 6)
    
    take_screenshot("checking_for_otp_email")
    
    print("📧 Look for an email from Microsoft with verification code")
    print("🔍 Click on the Microsoft email if you see it")
    
    if interactive_click("Microsoft email"):
        human_delay(2, 3)
        
        print("🔢 Look for the 6-digit verification code")
        print("📋 Copy the code and paste it here")
        
        otp = input("Enter the OTP code: ").strip()
        
        if len(otp) == 6 and otp.isdigit():
            print(f"✅ OTP received: {otp}")
            return otp
        else:
            print("❌ Invalid OTP format")
            return None
    
    return None

def enter_otp(otp):
    """Enter OTP in Xbox"""
    print(f"\n🔢 ENTERING OTP: {otp}")
    print("=" * 25)
    
    # Switch back to Xbox tab
    pyautogui.hotkey('command', '2')
    human_delay(1, 2)
    
    # Enter OTP
    pyautogui.write(otp)
    human_delay(1, 2)
    pyautogui.press('enter')
    human_delay(3, 5)
    
    print("✅ OTP entered!")

def complete_signup():
    """Complete the signup process"""
    print("\n✨ COMPLETING SIGNUP")
    print("=" * 25)
    
    take_screenshot("completing_signup")
    
    print("📅 Set birthdate to: June 02, 1988")
    print("👤 Enter name: Joe Volge")
    print("⏭️  Click through the remaining steps")
    
    input("Complete the signup manually and press Enter when done...")
    
    print("🎉 Account creation completed!")

def main():
    """Main automation workflow"""
    print("🚀 COMPLETE XBOX ACCOUNT AUTOMATION")
    print("=" * 50)
    print("This will:")
    print("1. Open Chrome incognito")
    print("2. Create temporary Gmail on smailpro.com")
    print("3. Navigate to Xbox and start signup")
    print("4. Get OTP from email and complete signup")
    print()
    print("⚠️  Move mouse to top-left corner to emergency stop")
    
    # Safety countdown
    for i in range(5, 0, -1):
        print(f"Starting in {i} seconds...")
        time.sleep(1)
    
    try:
        # Step 1: Open browser and navigate
        open_browser()
        
        # Step 2: Create temporary email
        email = create_temp_email()
        if not email:
            print("❌ Failed to create email")
            return
        
        # Save email
        with open("generated_email.txt", "w") as f:
            f.write(email)
        
        # Step 3: Navigate to Xbox
        navigate_to_xbox()
        
        # Step 4: Start Xbox signup
        if not xbox_signup(email):
            print("❌ Failed to start Xbox signup")
            return
        
        # Step 5: Get OTP
        otp = get_otp()
        if not otp:
            print("❌ Failed to get OTP")
            return
        
        # Step 6: Enter OTP
        enter_otp(otp)
        
        # Step 7: Complete signup
        complete_signup()
        
        print("\n🎉 AUTOMATION COMPLETED SUCCESSFULLY!")
        print(f"📧 Email used: {email}")
        print(f"🔢 OTP used: {otp}")
        
    except pyautogui.FailSafeException:
        print("❌ Emergency stop activated!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
