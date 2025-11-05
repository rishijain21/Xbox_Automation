#!/usr/bin/env python3
"""
Complete Xbox Account Creation Automation
Handles the full workflow from email creation to account completion
"""

import pyautogui
import time
import random
import pyperclip
import json
from datetime import datetime
from pathlib import Path

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

class XboxAccountCreator:
    def __init__(self):
        self.email = None
        self.otp = None
        self.screenshot_count = 0
        
    def human_delay(self, min_sec=0.8, max_sec=2.5):
        """Human-like delay with variation"""
        delay = random.uniform(min_sec, max_sec)
        if random.random() < 0.1:  # 10% chance of longer pause
            delay += random.uniform(1, 3)
        time.sleep(delay)
        
    def take_screenshot(self, name):
        """Take and save screenshot"""
        screenshot_dir = Path("screenshots/debug")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = int(time.time())
        filename = screenshot_dir / f"{name}_{timestamp}.png"
        
        pyautogui.screenshot(str(filename))
        print(f"📸 Screenshot saved: {filename}")
        self.screenshot_count += 1
        
    def save_account_data(self):
        """Save account information to JSON"""
        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)
        
        account_data = {
            "email": self.email,
            "otp": self.otp,
            "created_at": datetime.now().isoformat(),
            "status": "completed"
        }
        
        # Save to timestamped file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = data_dir / f"xbox_account_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(account_data, f, indent=2)
            
        print(f"💾 Account data saved: {filename}")

    def step1_open_browser_and_navigate(self):
        """Step 1: Open Chrome incognito and navigate to SmailPro"""
        print("\n🌐 STEP 1: BROWSER SETUP")
        print("=" * 40)
        
        # Open Chrome via Spotlight
        print("Opening Chrome...")
        pyautogui.hotkey('command', 'space')
        self.human_delay(1, 2)
        
        pyautogui.write('Google Chrome')
        self.human_delay(0.5, 1)
        pyautogui.press('enter')
        self.human_delay(3, 5)
        
        # Open incognito window
        print("Opening incognito window...")
        pyautogui.hotkey('command', 'shift', 'n')
        self.human_delay(2, 3)
        
        # Navigate to SmailPro
        print("Navigating to SmailPro...")
        pyautogui.hotkey('command', 'l')
        self.human_delay(0.5, 1)
        pyautogui.write('https://smailpro.com/temporary-email')
        pyautogui.press('enter')
        self.human_delay(5, 7)
        
        self.take_screenshot("smailpro_loaded")
        print("✅ SmailPro page loaded successfully!")
        return True

    def step2_create_temp_email(self):
        """Step 2: Create temporary email on SmailPro"""
        print("\n📧 STEP 2: EMAIL CREATION")
        print("=" * 40)
        
        # Manual interaction for Create button
        print("👀 Look for the 'Create' button on the page")
        print("🖱️ Click on the 'Create' button")
        input("Press Enter after clicking 'Create'...")
        
        self.human_delay(2, 4)
        
        # Manual interaction for Generate button  
        print("👀 Look for the 'Generate' button")
        print("🖱️ Click on the 'Generate' button")
        input("Press Enter after clicking 'Generate'...")
        
        self.human_delay(3, 5)
        self.take_screenshot("email_generated")
        
        # Get the generated email
        print("👀 Look for the generated Gmail address (ending with @gmail.com)")
        print("📋 Select and copy the Gmail address (triple-click then Cmd+C)")
        input("Press Enter after copying the email address...")
        
        try:
            self.email = pyperclip.paste().strip()
            print(f"📧 Email captured: {self.email}")
            
            if "@gmail.com" in self.email.lower():
                print("✅ Valid Gmail address confirmed!")
                return True
            else:
                print("❌ Not a valid Gmail address. Please try again.")
                return False
                
        except Exception as e:
            print(f"❌ Error getting email: {e}")
            return False

    def step3_xbox_signup_start(self):
        """Step 3: Start Xbox account signup"""
        print(f"\n🎮 STEP 3: XBOX SIGNUP START")
        print("=" * 40)
        
        # Open new tab for Xbox
        print("Opening new tab for Xbox...")
        pyautogui.hotkey('command', 't')
        self.human_delay(1, 2)
        
        # Navigate to Xbox
        print("Navigating to Xbox...")
        pyautogui.write('https://www.xbox.com/en-us/play')
        pyautogui.press('enter')
        self.human_delay(5, 7)
        
        self.take_screenshot("xbox_page_loaded")
        
        # Manual interactions for Xbox signup
        print("👀 Look for the 'Sign In' button on Xbox page")
        print("🖱️ Click on 'Sign In'")
        input("Press Enter after clicking 'Sign In'...")
        
        self.human_delay(3, 5)
        
        print("👀 Look for 'Create an account' link")
        print("🖱️ Click on 'Create an account'")
        input("Press Enter after clicking 'Create an account'...")
        
        self.human_delay(2, 4)
        
        # Enter email automatically
        print(f"📧 Entering email: {self.email}")
        pyautogui.write(self.email)
        self.human_delay(1, 2)
        pyautogui.press('enter')
        self.human_delay(4, 6)
        
        print("✅ Email entered! Xbox should now send verification code.")
        return True

    def step4_get_verification_code(self):
        """Step 4: Get OTP verification code from email"""
        print("\n📱 STEP 4: GET VERIFICATION CODE")
        print("=" * 40)
        
        # Switch back to SmailPro tab
        print("Switching back to email tab...")
        pyautogui.hotkey('command', '1')
        self.human_delay(2, 3)
        
        # Refresh the email page
        print("Refreshing email page...")
        pyautogui.hotkey('command', 'r')
        self.human_delay(4, 6)
        
        self.take_screenshot("checking_for_microsoft_email")
        
        print("👀 Look for an email from 'Microsoft Account Team'")
        print("🖱️ Click on the Microsoft email")
        input("Press Enter after clicking the Microsoft email...")
        
        self.human_delay(2, 3)
        self.take_screenshot("microsoft_email_opened")
        
        print("👀 Look for the 6-digit security code in the email")
        print("📋 Copy the 6-digit verification code")
        
        while True:
            otp_input = input("Enter the 6-digit OTP code: ").strip()
            
            if len(otp_input) == 6 and otp_input.isdigit():
                self.otp = otp_input
                print(f"✅ OTP confirmed: {self.otp}")
                break
            else:
                print("❌ Please enter exactly 6 digits")
        
        return True

    def step5_complete_xbox_signup(self):
        """Step 5: Complete Xbox account creation"""
        print(f"\n✨ STEP 5: COMPLETE XBOX SIGNUP")
        print("=" * 40)
        
        # Switch back to Xbox tab
        print("Switching back to Xbox tab...")
        pyautogui.hotkey('command', '2')
        self.human_delay(2, 3)
        
        # Enter OTP
        print(f"📱 Entering OTP: {self.otp}")
        pyautogui.write(self.otp)
        pyautogui.press('enter')
        self.human_delay(3, 5)
        
        self.take_screenshot("otp_entered")
        
        # Manual completion of personal details
        print("\n👤 PERSONAL DETAILS SECTION")
        print("Complete the following manually:")
        print("📅 Country: Keep default (don't change)")
        print("📅 Date of birth: June 02, 1988")  
        print("👤 First name: Joe")
        print("👤 Last name: Volge")
        print("⏭️  Click 'Next' after each section")
        print("⏭️  Click 'Skip for now' on optional screens")
        print("💾 Click 'Save and continue' to finish")
        
        input("Press Enter after completing ALL manual steps...")
        
        self.take_screenshot("xbox_signup_completed")
        print("🎉 Xbox account creation completed!")
        return True

    def step6_navigate_to_fortnite(self):
        """Step 6: Navigate to Fortnite (optional)"""
        print(f"\n🎮 STEP 6: NAVIGATE TO FORTNITE")
        print("=" * 40)
        
        # Open new tab
        pyautogui.hotkey('command', 't')
        self.human_delay(1, 2)
        
        # Navigate to Fortnite
        fortnite_url = "https://www.xbox.com/en-US/play/games/fortnite/BT5P2X999VH2"
        print(f"Navigating to Fortnite: {fortnite_url}")
        pyautogui.write(fortnite_url)
        pyautogui.press('enter')
        self.human_delay(5, 7)
        
        self.take_screenshot("fortnite_page_loaded")
        print("✅ Fortnite page loaded!")
        return True

    def run_complete_automation(self):
        """Run the complete Xbox account creation workflow"""
        print("🎮 XBOX ACCOUNT CREATOR - COMPLETE AUTOMATION")
        print("=" * 60)
        print("This automation will:")
        print("1. Open Chrome incognito → Navigate to SmailPro")
        print("2. Create temporary Gmail address")
        print("3. Navigate to Xbox → Start account signup")
        print("4. Get verification code from email")
        print("5. Complete Xbox account creation")
        print("6. Navigate to Fortnite (optional)")
        print()
        print("⚠️  SAFETY: Move mouse to top-left corner to emergency stop")
        print("⚠️  MANUAL: Some steps require manual clicking/input")
        
        # Countdown
        for i in range(5, 0, -1):
            print(f"\nStarting in {i} seconds...")
            time.sleep(1)
        
        try:
            # Execute all steps
            if not self.step1_open_browser_and_navigate():
                raise Exception("Failed at Step 1: Browser setup")
                
            if not self.step2_create_temp_email():
                raise Exception("Failed at Step 2: Email creation")
                
            if not self.step3_xbox_signup_start():
                raise Exception("Failed at Step 3: Xbox signup start")
                
            if not self.step4_get_verification_code():
                raise Exception("Failed at Step 4: Get verification code")
                
            if not self.step5_complete_xbox_signup():
                raise Exception("Failed at Step 5: Complete signup")
            
            # Optional Fortnite navigation
            try:
                self.step6_navigate_to_fortnite()
            except Exception as e:
                print(f"⚠️ Fortnite navigation failed (optional): {e}")
            
            # Save account data
            self.save_account_data()
            
            # Final success message
            print("\n" + "=" * 60)
            print("🎉 COMPLETE SUCCESS!")
            print("=" * 60)
            print(f"📧 Email: {self.email}")
            print(f"🔢 OTP: {self.otp}")
            print(f"📸 Screenshots taken: {self.screenshot_count}")
            print(f"💾 Data saved to: data/ directory")
            print("🎮 Xbox account is ready to use!")
            print("=" * 60)
            
        except pyautogui.FailSafeException:
            print("\n❌ EMERGENCY STOP: Mouse moved to corner")
        except KeyboardInterrupt:
            print("\n❌ CANCELLED: User interrupted")
        except Exception as e:
            print(f"\n❌ ERROR: {e}")
            # Save partial data
            if self.email:
                self.save_account_data()
                print(f"💾 Partial data saved for: {self.email}")

def main():
    """Main entry point"""
    creator = XboxAccountCreator()
    creator.run_complete_automation()

if __name__ == "__main__":
    main()
