#!/usr/bin/env python3
"""
Xbox Account Creation - Organized Step by Step
"""

import sys
import os
import pyautogui
import pyperclip
import time
import json
from datetime import datetime

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def setup_pyautogui():
    """Configure PyAutoGUI settings"""
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.3

def human_delay(min_sec=1, max_sec=3):
    """Human-like delay"""
    import random
    time.sleep(random.uniform(min_sec, max_sec))

def take_screenshot(name):
    """Take a screenshot"""
    from pathlib import Path
    screenshot_dir = Path("screenshots/debug")
    screenshot_dir.mkdir(exist_ok=True)
    
    timestamp = int(time.time())
    filename = screenshot_dir / f"{name}_{timestamp}.png"
    
    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    print(f"📸 Screenshot: {filename}")

def save_account_info(email, otp=None):
    """Save account information"""
    from pathlib import Path
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    account = {
        "email": email,
        "otp": otp,
        "created_at": datetime.now().isoformat()
    }
    
    with open(data_dir / "latest_account.json", "w") as f:
        json.dump(account, f, indent=2)
    
    print(f"💾 Account saved: {email}")

def step1_open_browser():
    """Step 1: Open Chrome and navigate to SmailPro"""
    print("\n🌐 STEP 1: OPENING BROWSER")
    print("=" * 40)
    
    input("Press Enter to start...")
    
    # Open Chrome via Spotlight
    pyautogui.hotkey('command', 'space')
    time.sleep(1)
    pyautogui.write('Google Chrome')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(3)
    
    # Open incognito
    pyautogui.hotkey('command', 'shift', 'n')
    time.sleep(2)
    
    # Navigate to SmailPro
    pyautogui.hotkey('command', 'l')
    time.sleep(0.5)
    pyautogui.write('https://smailpro.com/temporary-email')
    pyautogui.press('enter')
    time.sleep(5)
    
    take_screenshot("smailpro_loaded")
    print("✅ SmailPro page loaded!")

def step2_create_email():
    """Step 2: Create temporary email"""
    print("\n📧 STEP 2: CREATE TEMPORARY EMAIL")
    print("=" * 40)
    
    print("1. Find and click the 'Create' button")
    input("Press Enter after clicking Create...")
    
    print("2. Find and click the 'Generate' button")
    input("Press Enter after clicking Generate...")
    
    print("3. Copy the generated Gmail address")
    input("Press Enter after copying the email...")
    
    email = pyperclip.paste().strip()
    print(f"✅ Email created: {email}")
    
    save_account_info(email)
    return email

def step3_xbox_signup(email):
    """Step 3: Xbox account signup"""
    print(f"\n🎮 STEP 3: XBOX SIGNUP")
    print("=" * 40)
    
    # Open new tab for Xbox
    pyautogui.hotkey('command', 't')
    time.sleep(1)
    
    # Navigate to Xbox
    pyautogui.write('https://www.xbox.com/en-us/play')
    pyautogui.press('enter')
    time.sleep(5)
    
    take_screenshot("xbox_loaded")
    
    print("1. Find and click 'Sign In' button")
    input("Press Enter after clicking Sign In...")
    
    print("2. Find and click 'Create Account' link")
    input("Press Enter after clicking Create Account...")
    
    # Enter email automatically
    print(f"3. Entering email: {email}")
    pyautogui.write(email)
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(4)
    
    print("✅ Email entered! Waiting for OTP verification...")

def step4_get_otp():
    """Step 4: Get OTP from email"""
    print("\n📱 STEP 4: GET OTP FROM EMAIL")
    print("=" * 40)
    
    # Switch back to email tab
    pyautogui.hotkey('command', '1')
    time.sleep(2)
    
    # Refresh page
    pyautogui.hotkey('command', 'r')
    time.sleep(4)
    
    take_screenshot("checking_for_emails")
    
    print("1. Look for email from 'Microsoft Account Team'")
    print("2. Click on the Microsoft email")
    print("3. Find the 6-digit verification code")
    
    otp = input("Enter the 6-digit OTP code: ").strip()
    
    if len(otp) == 6 and otp.isdigit():
        print(f"✅ OTP received: {otp}")
        return otp
    else:
        print("❌ Invalid OTP format")
        return None

def step5_complete_signup(email, otp):
    """Step 5: Complete Xbox signup"""
    print(f"\n✨ STEP 5: COMPLETE SIGNUP")
    print("=" * 40)
    
    # Switch back to Xbox tab
    pyautogui.hotkey('command', '2')
    time.sleep(2)
    
    # Enter OTP
    print(f"Entering OTP: {otp}")
    pyautogui.write(otp)
    pyautogui.press('enter')
    time.sleep(4)
    
    take_screenshot("otp_entered")
    
    print("Manual steps:")
    print(f"• Set birthdate: June 02, 1988")
    print(f"• First name: Joe")
    print(f"• Last name: Volge") 
    print("• Skip optional steps")
    
    input("Press Enter after completing all manual steps...")
    
    # Save final account info
    save_account_info(email, otp)
    
    take_screenshot("account_completed")
    print("🎉 Xbox account creation completed!")

def main():
    """Main automation workflow"""
    print("🎮 XBOX ACCOUNT CREATOR - ORGANIZED")
    print("=" * 50)
    
    # Setup
    setup_pyautogui()
    
    print("This script will guide you through:")
    print("1. Opening Chrome incognito → SmailPro")
    print("2. Creating temporary Gmail address")
    print("3. Opening Xbox → Starting signup")
    print("4. Getting OTP from email")
    print("5. Completing Xbox account creation")
    print()
    print("⚠️  Move mouse to top-left corner to emergency stop")
    
    # Countdown
    for i in range(5, 0, -1):
        print(f"Starting in {i}...")
        time.sleep(1)
    
    try:
        # Run all steps
        step1_open_browser()
        email = step2_create_email()
        step3_xbox_signup(email)
        otp = step4_get_otp()
        
        if otp:
            step5_complete_signup(email, otp)
            
            print("\n" + "="*50)
            print("🎉 SUCCESS!")
            print("="*50)
            print(f"📧 Email: {email}")
            print(f"🔢 OTP: {otp}")
            print(f"📁 Data: data/latest_account.json")
            print("="*50)
        else:
            print("❌ Failed to get valid OTP")
            
    except pyautogui.FailSafeException:
        print("❌ Emergency stop activated!")
    except KeyboardInterrupt:
        print("❌ Cancelled by user")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
