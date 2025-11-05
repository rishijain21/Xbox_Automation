#!/usr/bin/env python3
"""
Step by Step Xbox Automation - Manual Control
"""

import pyautogui
import time
import pyperclip

def step1_open_browser():
    print("🌐 STEP 1: Opening Browser")
    input("Press Enter to open Chrome incognito and navigate to smailpro...")
    
    pyautogui.hotkey('command', 'space')
    time.sleep(1)
    pyautogui.write('Google Chrome')
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(3)
    
    pyautogui.hotkey('command', 'shift', 'n')
    time.sleep(2)
    
    pyautogui.hotkey('command', 'l')
    time.sleep(0.5)
    pyautogui.write('https://smailpro.com/temporary-email')
    pyautogui.press('enter')
    time.sleep(5)
    
    print("✅ Browser ready!")

def step2_create_email():
    print("\n📧 STEP 2: Create Email")
    print("Manually click 'Create' button on the page")
    input("Press Enter after clicking Create...")
    
    print("Manually click 'Generate' button")  
    input("Press Enter after clicking Generate...")
    
    print("Copy the generated Gmail address")
    input("Press Enter after copying email...")
    
    email = pyperclip.paste().strip()
    print(f"✅ Email: {email}")
    return email

def step3_xbox_signup(email):
    print(f"\n🎮 STEP 3: Xbox Signup")
    input("Press Enter to open Xbox in new tab...")
    
    pyautogui.hotkey('command', 't')
    time.sleep(1)
    pyautogui.write('https://www.xbox.com/en-us/play')
    pyautogui.press('enter')
    time.sleep(5)
    
    print("Manually click 'Sign In' on Xbox page")
    input("Press Enter after clicking Sign In...")
    
    print("Manually click 'Create Account'") 
    input("Press Enter after clicking Create Account...")
    
    print(f"Entering email: {email}")
    pyautogui.write(email)
    time.sleep(1)
    pyautogui.press('enter')
    
    print("✅ Email entered!")

def step4_get_otp():
    print("\n📱 STEP 4: Get OTP")
    input("Press Enter to switch back to email tab...")
    
    pyautogui.hotkey('command', '1')  # Switch to first tab
    time.sleep(2)
    pyautogui.hotkey('command', 'r')  # Refresh
    time.sleep(4)
    
    print("Find Microsoft email and copy the 6-digit code")
    otp = input("Enter the OTP code: ")
    return otp

def step5_complete_signup(otp):
    print(f"\n✨ STEP 5: Complete Signup")
    input("Press Enter to switch to Xbox tab...")
    
    pyautogui.hotkey('command', '2')  # Switch to Xbox tab
    time.sleep(1)
    
    print(f"Entering OTP: {otp}")
    pyautogui.write(otp)
    pyautogui.press('enter')
    
    print("Complete the rest manually:")
    print("- Set birthdate: June 02, 1988")
    print("- Name: Joe Volge")
    print("- Skip additional steps")
    
    input("Press Enter when account is created...")
    print("🎉 Done!")

def main():
    print("🎮 XBOX ACCOUNT CREATOR - STEP BY STEP")
    print("=" * 50)
    
    email = None
    otp = None
    
    try:
        step1_open_browser()
        email = step2_create_email()
        step3_xbox_signup(email)
        otp = step4_get_otp()
        step5_complete_signup(otp)
        
        # Save results
        with open("account_info.txt", "w") as f:
            f.write(f"Email: {email}\nOTP: {otp}\n")
        
        print(f"✅ Account created with email: {email}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
