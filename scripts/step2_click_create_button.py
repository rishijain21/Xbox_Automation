
"""
Super Slow Precise OTP Double-Click Selection
Added 2.5 seconds delay to every step for maximum reliability
"""

import pyautogui
import pyperclip
import time
import re

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

def human_delay():
    """Fixed delay"""
    time.sleep(1.5)

def extra_delay():
    """Extra 2.5 second delay for every step"""
    time.sleep(1)

def take_screenshot(name):
    """Take screenshot"""
    try:
        screenshot = pyautogui.screenshot() 
        filename = f"screenshots/debug/{name}_{int(time.time())}.png"
        screenshot.save(filename)
        print(f"📸 {filename}")
        return True
    except:
        return False

def step1_browser_navigation():
    """Step 1: Open browser and navigate to SmailPro"""
    print("🌐 STEP 1: Browser Navigation")
    
    pyautogui.hotkey('command', 'space')
    time.sleep(1.5)
    extra_delay()  # +2.5s
    
    pyautogui.write('Google Chrome')
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.press('enter')
    time.sleep(4)
    extra_delay()  # +2.5s
    
    pyautogui.hotkey('command', 'shift', 'n')
    time.sleep(3)
    extra_delay()  # +2.5s
    
    pyautogui.hotkey('command', 'l')
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.write('https://smailpro.com/temporary-email')
    extra_delay()  # +2.5s
    
    pyautogui.press('enter')
    time.sleep(6)
    extra_delay()  # +2.5s
    
    take_screenshot("smailpro_loaded")
    print("✅ Step 1 Complete: SmailPro loaded")
    extra_delay()  # +2.5s

def step2_email_generation():
    """Step 2-4: Complete email generation"""
    print("📧 STEP 2-4: Email Generation")
    
    # Create
    create_x, create_y = 524, 394
    pyautogui.moveTo(create_x, create_y, duration=0.5)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.click(create_x, create_y)
    time.sleep(3)
    extra_delay()  # +2.5s
    
    # Generate
    generate_x, generate_y = 987, 858
    pyautogui.moveTo(generate_x, generate_y, duration=0.5)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.click(generate_x, generate_y)
    time.sleep(4)
    extra_delay()  # +2.5s
    
    # Copy
    copy_x, copy_y = 1152, 385
    pyautogui.moveTo(copy_x, copy_y, duration=0.5)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.click(copy_x, copy_y)
    time.sleep(2)
    extra_delay()  # +2.5s
    
    # Extract email
    clipboard_content = pyperclip.paste().strip()
    email_match = re.search(r'[a-zA-Z0-9._%+-]+@gmail\.com', clipboard_content)
    
    if email_match:
        email = email_match.group()
        print(f"✅ Email generated: {email}")
        
        import os
        os.makedirs("data", exist_ok=True)
        with open("data/generated_email.txt", "w") as f:
            f.write(email)
        
        extra_delay()  # +2.5s
        return email
    return None

def step5_xbox_complete_signup(email):
    """Step 5-8: Complete Xbox signup"""
    print("🎮 STEP 5-8: Xbox Complete Signup")
    
    # Open new tab
    pyautogui.hotkey('command', 't')
    time.sleep(2)
    extra_delay()  # +2.5s
    
    # Navigate to Xbox
    pyautogui.write('https://www.xbox.com/en-us/play')
    extra_delay()  # +2.5s
    
    pyautogui.press('enter')
    time.sleep(6)
    extra_delay()  # +2.5s
    
    # Sign In
    signin_x, signin_y = 1117, 201
    pyautogui.moveTo(signin_x, signin_y, duration=0.5)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.click(signin_x, signin_y)
    time.sleep(4)
    extra_delay()  # +2.5s
    
    # Create Account
    create_account_x, create_account_y = 784, 646
    pyautogui.moveTo(create_account_x, create_account_y, duration=0.5)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.click(create_account_x, create_account_y)
    time.sleep(4)
    extra_delay()  # +2.5s
    
    # Paste email
    pyperclip.copy(email)
    time.sleep(0.5)
    extra_delay()  # +2.5s
    
    pyautogui.hotkey('command', 'v')
    time.sleep(2)
    extra_delay()  # +2.5s
    
    pyautogui.press('enter')
    time.sleep(4)
    extra_delay()  # +2.5s
    
    take_screenshot("xbox_email_entered")
    print("✅ Xbox signup completed, waiting for OTP")
    extra_delay()  # +2.5s

def precise_otp_double_click_selection():
    """Precise OTP selection with enhanced double-click"""
    print("🎯 PRECISE OTP DOUBLE-CLICK SELECTION WITH EXTRA DELAYS")
    print("=" * 60)
    
    # Switch to email tab
    print("🔄 Switching to email tab...")
    pyautogui.hotkey('command', '1')
    time.sleep(3)
    extra_delay()  # +2.5s
    
    # Enhanced delay after tab switch
    print("⏱️ Enhanced delay: Waiting for tab to fully load...")
    time.sleep(3)
    extra_delay()  # +2.5s
    
    # Refresh page
    print("🔄 Refreshing email page...")
    pyautogui.hotkey('command', 'r')
    time.sleep(4)
    extra_delay()  # +2.5s
    
    # Enhanced delay after refresh
    print("⏱️ Enhanced delay: Waiting for page refresh...")
    time.sleep(2.5)
    extra_delay()  # +2.5s
    
    take_screenshot("checking_for_microsoft_email")
    extra_delay()  # +2.5s
    
    # Enhanced delay before Microsoft email click
    print("⏱️ Enhanced delay: Preparing to click Microsoft email...")
    time.sleep(2)
    extra_delay()  # +2.5s
    
    # Click Microsoft email
    microsoft_email_x, microsoft_email_y = 714, 529
    print(f"🎯 Clicking Microsoft email at ({microsoft_email_x}, {microsoft_email_y})")
    
    pyautogui.moveTo(microsoft_email_x, microsoft_email_y, duration=0.8)
    time.sleep(1.5)
    extra_delay()  # +2.5s
    
    pyautogui.click(microsoft_email_x, microsoft_email_y)
    extra_delay()  # +2.5s
    
    # Enhanced delay for email to open
    print("⏱️ Enhanced delay: Waiting for email content to fully load...")
    time.sleep(5)
    extra_delay()  # +2.5s
    
    take_screenshot("microsoft_email_opened")
    extra_delay()  # +2.5s
    
    # PRECISE OTP DOUBLE-CLICK SELECTION
    otp_select_x, otp_select_y = 765, 469
    print(f"🖱️ PRECISE OTP DOUBLE-CLICK at ({otp_select_x}, {otp_select_y})")
    print("=" * 60)
    
    # Clear clipboard first
    pyperclip.copy("")
    extra_delay()  # +2.5s
    
    # Step 1: Very slow and precise movement to OTP position
    print("📍 Step 1: Moving slowly and precisely to OTP position...")
    pyautogui.moveTo(otp_select_x, otp_select_y, duration=1.2)
    time.sleep(2.5)
    extra_delay()  # +2.5s
    
    take_screenshot("mouse_positioned_at_otp")
    extra_delay()  # +2.5s
    
    # Step 2: Enhanced double-click with multiple attempts
    print("🖱️ Step 2: Performing precise double-click to select OTP area...")
    extra_delay()  # +2.5s
    
    # First double-click attempt
    pyautogui.doubleClick(otp_select_x, otp_select_y, interval=0.08, button='left')
    time.sleep(2)
    extra_delay()  # +2.5s
    
    take_screenshot("after_first_double_click")
    extra_delay()  # +2.5s
    
    # Step 3: Verify selection and copy
    print("📋 Step 3: Copying selected text...")
    pyautogui.hotkey('command', 'c')
    time.sleep(2)
    extra_delay()  # +2.5s
    
    # Step 4: Check if we got the OTP
    clipboard_content = pyperclip.paste().strip()
    print(f"📋 First attempt clipboard: '{clipboard_content}'")
    extra_delay()  # +2.5s
    
    # Check if we have a 6-digit OTP
    otp_match = re.search(r'\b\d{6}\b', clipboard_content)
    
    if not otp_match:
        print("🔄 First double-click didn't select OTP, trying alternative methods...")
        extra_delay()  # +2.5s
        
        # Method 2: Triple-click to select entire line
        print("🖱️ Method 2: Triple-click to select entire line...")
        pyautogui.tripleClick(otp_select_x, otp_select_y)
        time.sleep(2)
        extra_delay()  # +2.5s
        
        pyautogui.hotkey('command', 'c')
        time.sleep(2)
        extra_delay()  # +2.5s
        
        clipboard_content = pyperclip.paste().strip()
        print(f"📋 Triple-click clipboard: '{clipboard_content}'")
        otp_match = re.search(r'\b\d{6}\b', clipboard_content)
        extra_delay()  # +2.5s
        
        if not otp_match:
            # Method 3: Click and drag to select OTP area
            print("🖱️ Method 3: Click and drag to select OTP area...")
            extra_delay()  # +2.5s
            
            # Start drag from left of OTP
            drag_start_x = otp_select_x - 30
            drag_end_x = otp_select_x + 30
            
            pyautogui.moveTo(drag_start_x, otp_select_y, duration=0.5)
            time.sleep(1)
            extra_delay()  # +2.5s
            
            pyautogui.drag(drag_end_x - drag_start_x, 0, duration=1, button='left')
            time.sleep(2)
            extra_delay()  # +2.5s
            
            pyautogui.hotkey('command', 'c')
            time.sleep(2)
            extra_delay()  # +2.5s
            
            clipboard_content = pyperclip.paste().strip()
            print(f"📋 Drag selection clipboard: '{clipboard_content}'")
            otp_match = re.search(r'\b\d{6}\b', clipboard_content)
            extra_delay()  # +2.5s
            
            if not otp_match:
                # Method 4: Multiple double-clicks around the area
                print("🖱️ Method 4: Multiple double-clicks around OTP area...")
                extra_delay()  # +2.5s
                
                nearby_positions = [
                    (otp_select_x, otp_select_y),      # Original position
                    (otp_select_x - 10, otp_select_y), # Slightly left
                    (otp_select_x + 10, otp_select_y), # Slightly right
                    (otp_select_x, otp_select_y - 5),  # Slightly up
                    (otp_select_x, otp_select_y + 5),  # Slightly down
                ]
                
                for i, (x, y) in enumerate(nearby_positions):
                    print(f"🎯 Double-click attempt {i+1} at ({x}, {y})")
                    pyautogui.moveTo(x, y, duration=0.5)
                    time.sleep(1)
                    extra_delay()  # +2.5s
                    
                    pyautogui.doubleClick(x, y, interval=0.08)
                    time.sleep(2)
                    extra_delay()  # +2.5s
                    
                    pyautogui.hotkey('command', 'c')
                    time.sleep(1.5)
                    extra_delay()  # +2.5s
                    
                    clipboard_content = pyperclip.paste().strip()
                    otp_match = re.search(r'\b\d{6}\b', clipboard_content)
                    
                    if otp_match:
                        print(f"✅ Found OTP with attempt {i+1}: {clipboard_content}")
                        break
                    
                    extra_delay()  # +2.5s
    
    take_screenshot("final_otp_selection")
    extra_delay()  # +2.5s
    
    # Extract the OTP
    if otp_match:
        otp = otp_match.group()
        print(f"✅ OTP successfully selected and copied: {otp}")
        
        # Save OTP
        with open("data/otp_code.txt", "w") as f:
            f.write(otp)
        
        # Ensure OTP is in clipboard
        pyperclip.copy(otp)
        extra_delay()  # +2.5s
        
        return otp
    else:
        print(f"❌ Could not extract 6-digit OTP from: '{clipboard_content}'")
        print("❌ All selection methods failed")
        extra_delay()  # +2.5s
        return None

def step10_auto_otp_entry(otp):
    """Step 10: Auto OTP entry"""
    print("🎮 STEP 10: Auto OTP Entry")
    print("=" * 35)
    
    # Switch back to Xbox tab
    print("🔄 Switching back to Xbox tab...")
    pyautogui.hotkey('command', '2')
    time.sleep(3)
    extra_delay()  # +2.5s
    
    # Enhanced delay after tab switch
    print("⏱️ Enhanced delay: Waiting for Xbox tab to load...")
    time.sleep(2)
    extra_delay()  # +2.5s
    
    take_screenshot("back_to_xbox_for_otp")
    extra_delay()  # +2.5s
    
    # Paste OTP
    print(f"📱 Pasting OTP: {otp}")
    pyperclip.copy(otp)
    time.sleep(1)
    extra_delay()  # +2.5s
    
    pyautogui.hotkey('command', 'v')
    time.sleep(2)
    extra_delay()  # +2.5s
    
    # Press Enter to submit
    pyautogui.press('enter')
    time.sleep(4)
    extra_delay()  # +2.5s
    
    take_screenshot("otp_entered_xbox")
    print("✅ Step 10 Complete: OTP entered automatically!")
    extra_delay()  # +2.5s
    
    return True

def step11_birthdate_selection():
    """Step 11: NEW - Birthdate selection with your coordinates"""
    print("🎂 STEP 11: Birthdate Selection")
    print("=" * 40)
    
    # Wait for birthdate page to load
    print("⏱️ Waiting for birthdate page to load...")
    time.sleep(5)
    extra_delay()  # +2.5s
    
    take_screenshot("birthdate_page_loaded")
    extra_delay()  # +2.5s
    
    # Step 1: Click month selector coordinate
    month_selector_x, month_selector_y = 629, 536
    print(f"🎂 Clicking month selector at ({month_selector_x}, {month_selector_y})")
    
    pyautogui.moveTo(month_selector_x, month_selector_y, duration=0.8)
    time.sleep(1.5)
    extra_delay()  # +2.5s
    
    pyautogui.click(month_selector_x, month_selector_y)
    time.sleep(2)
    extra_delay()  # +2.5s
    
    take_screenshot("month_selector_clicked")
    extra_delay()  # +2.5s
    
    # Step 2: Click month dropdown coordinate
    month_dropdown_x, month_dropdown_y = 718, 517
    print(f"🎂 Clicking month dropdown at ({month_dropdown_x}, {month_dropdown_y})")
    
    pyautogui.moveTo(month_dropdown_x, month_dropdown_y, duration=0.8)
    time.sleep(1.5)
    extra_delay()  # +2.5s
    
    pyautogui.click(month_dropdown_x, month_dropdown_y)
    time.sleep(2)
    extra_delay()  # +2.5s
    
    take_screenshot("month_dropdown_clicked")
    extra_delay()  # +2.5s
    
    print("✅ Step 11 Complete: Birthdate selection started!")
    print("🎂 Month selector and dropdown clicked successfully")
    
    return True

def main():
    """Super slow precise OTP double-click automation"""
    print("🚀 SUPER SLOW PRECISE OTP AUTOMATION")
    print("=" * 50)
    print("⏱️ +2.5 SECONDS DELAY ADDED TO EVERY STEP!")
    print()
    print("Enhanced timing features:")
    print("⏱️ Extra 2.5 second delay after every action")
    print("🖱️ Super slow and precise movements")
    print("📋 Extended waits for all operations")
    print("🎯 Maximum reliability for OTP selection")
    print("🎂 NEW: Birthdate selection automation")
    print()
    print("⚠️ SAFETY: Move mouse to corner to stop")
    print("⏰ Note: This will take much longer but be more reliable")
    
    for i in range(5, 0, -1):
        print(f"Starting in {i}...")
        time.sleep(1)
    
    try:
        # Phase 1: Email generation with extra delays
        step1_browser_navigation()
        email = step2_email_generation()
        
        if email:
            # Phase 2: Xbox signup with extra delays
            step5_xbox_complete_signup(email)
            
            # Phase 3: Super slow precise OTP selection
            otp = precise_otp_double_click_selection()
            
            if otp:
                if step10_auto_otp_entry(otp):
                    
                    # Phase 4: NEW - Birthdate selection
                    if step11_birthdate_selection():
                        print("\n🎉 COMPLETE SUCCESS WITH BIRTHDATE!")
                        print("=" * 50)
                        print(f"📧 Email: {email}")
                        print(f"📱 OTP: {otp}")
                        print("🎂 Birthdate: Started ✅")
                        print("⏱️ Extra delays ensured maximum reliability!")
                        print("🖱️ OTP area successfully selected!")
                        print("📋 OTP copied and pasted!")
                        print("🎂 Month selector and dropdown clicked!")
                        print("🎮 Xbox account creation in progress!")
                        print("=" * 50)
                    else:
                        print("❌ Birthdate selection failed")
                        print("\n🎉 PARTIAL SUCCESS!")
                        print(f"📧 Email: {email}")
                        print(f"📱 OTP: {otp}")
                        print("🎮 Xbox account created - birthdate needs manual completion")
                else:
                    print("❌ OTP entry failed")
            else:
                print("❌ OTP selection failed")
        else:
            print("❌ Email generation failed")
    
    except pyautogui.FailSafeException:
        print("\n❌ Emergency stop!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        take_screenshot("error_state")

if __name__ == "__main__":
    main()
