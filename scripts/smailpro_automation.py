#!/usr/bin/env python3
"""
SmailPro Automation - Find and interact with page elements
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

def find_and_click_text(text, confidence=0.8):
    """Find text on screen and click it"""
    try:
        print(f"🔍 Looking for text: '{text}'")
        
        # Take screenshot first
        take_screenshot(f"before_find_{text.replace(' ', '_')}")
        
        # Try to find the text (this is basic - we'll improve it)
        # For now, let's use coordinates based on common locations
        
        if "create" in text.lower():
            # Common locations for Create button
            possible_locations = [
                (735, 300),  # Center area
                (735, 350),  # Slightly lower
                (735, 400),  # Lower center
                (500, 300),  # Left of center
                (900, 300),  # Right of center
            ]
        else:
            # Default locations
            possible_locations = [(735, 400)]
        
        for x, y in possible_locations:
            print(f"🎯 Trying location: ({x}, {y})")
            pyautogui.moveTo(x, y)
            human_delay(0.5, 1.0)
            pyautogui.click()
            human_delay(1, 2)
            
            # Take screenshot after click
            take_screenshot(f"after_click_{x}_{y}")
            
            # Ask user if it worked
            result = input(f"Did clicking at ({x}, {y}) work? (y/n): ").lower()
            if result == 'y':
                print(f"✅ Successfully clicked '{text}' at ({x}, {y})")
                return True
        
        print(f"❌ Could not find '{text}'")
        return False
        
    except Exception as e:
        print(f"❌ Error finding text '{text}': {e}")
        return False

def manual_element_finder():
    """Interactive element finder"""
    print("\n🎯 INTERACTIVE ELEMENT FINDER")
    print("=" * 40)
    print("Instructions:")
    print("1. I'll take a screenshot")
    print("2. You tell me the coordinates of elements you want to click")
    print("3. We'll test clicking those coordinates")
    
    # Take current screenshot
    screenshot_file = take_screenshot("current_page")
    print(f"📸 Screenshot saved: {screenshot_file}")
    
    print("\n🖱️  Move your mouse to the 'Create' button and tell me the coordinates")
    print("💡 You can see coordinates in the terminal or use: python -c \"import pyautogui; print(pyautogui.position())\"")
    
    # Get coordinates from user
    try:
        coords_input = input("\nEnter coordinates (x,y) or press Enter to use mouse position: ").strip()
        
        if coords_input:
            x, y = map(int, coords_input.split(','))
        else:
            x, y = pyautogui.position()
        
        print(f"🎯 Will click at: ({x}, {y})")
        
        # Confirm and click
        confirm = input("Click this location? (y/n): ").lower()
        if confirm == 'y':
            pyautogui.click(x, y)
            human_delay(1, 2)
            take_screenshot("after_manual_click")
            print("✅ Clicked!")
            return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    return False

def smailpro_workflow():
    """Complete SmailPro workflow"""
    print("📧 Starting SmailPro Email Creation")
    print("=" * 40)
    
    # Step 1: Take screenshot of current page
    take_screenshot("smailpro_loaded")
    
    # Step 2: Find and click Create button
    print("\n🔘 Step 1: Looking for 'Create' button")
    
    # Try automated finding first
    if not find_and_click_text("Create"):
        print("🤷 Automated search failed. Let's do it manually.")
        if not manual_element_finder():
            print("❌ Failed to find Create button")
            return False
    
    human_delay(2, 3)
    
    # Step 3: Look for Generate button
    print("\n🔘 Step 2: Looking for 'Generate' button")
    take_screenshot("after_create_click")
    
    if not find_and_click_text("Generate"):
        print("🤷 Let's find Generate button manually")
        if not manual_element_finder():
            print("❌ Failed to find Generate button")
            return False
    
    human_delay(3, 4)
    
    # Step 4: Look for email address
    print("\n📧 Step 3: Looking for generated email")
    take_screenshot("after_generate_click")
    
    print("👀 Please manually select the generated Gmail address and copy it")
    input("Press Enter after copying the email...")
    
    # Get the copied email
    try:
        email = pyperclip.paste().strip()
        print(f"📋 Copied email: {email}")
        
        if "@gmail.com" in email:
            print("✅ Valid Gmail address found!")
            return email
        else:
            print("⚠️  Email doesn't contain @gmail.com. Please try again.")
            return None
            
    except Exception as e:
        print(f"❌ Error getting email: {e}")
        return None

def main():
    """Main function"""
    print("🚀 SmailPro Automation - Interactive Mode")
    print("=" * 50)
    print("⚠️  This script will help you interact with smailpro.com")
    print("⚠️  Make sure the page is loaded before continuing")
    
    # Safety countdown
    for i in range(3, 0, -1):
        print(f"Starting in {i} seconds...")
        time.sleep(1)
    
    try:
        email = smailpro_workflow()
        
        if email:
            print(f"\n🎉 Success! Generated email: {email}")
            
            # Save email to file
            with open("generated_email.txt", "w") as f:
                f.write(email)
            print("💾 Email saved to generated_email.txt")
        else:
            print("❌ Failed to generate email")
        
    except pyautogui.FailSafeException:
        print("❌ Emergency stop activated!")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
