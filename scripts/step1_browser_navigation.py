
"""
Step 2: Click the Create Button on SmailPro (Adjusted Coordinates)
Coordinates moved up by ~1cm (approximately 37 pixels on most screens)
"""

import pyautogui
import time
import random
import cv2
import numpy as np
from PIL import Image

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.3

def human_delay(min_sec=0.8, max_sec=2.5):
    """Human-like delay with variation"""
    delay = random.uniform(min_sec, max_sec)
    if random.random() < 0.1:  # 10% chance of longer pause
        delay += random.uniform(1, 2)
    
    print(f"⏱️  Waiting {delay:.1f} seconds...")
    time.sleep(delay)

def take_screenshot(name):
    """Take a screenshot for debugging"""
    try:
        screenshot = pyautogui.screenshot()
        filename = f"screenshots/debug/{name}_{int(time.time())}.png"
        screenshot.save(filename)
        print(f"📸 Screenshot saved: {filename}")
        return screenshot
    except Exception as e:
        print(f"⚠️ Screenshot failed: {e}")
        return None

def find_green_create_button():
    """Find the green Create button using color detection"""
    print("🎨 Method 1: Finding Create button by green color...")
    
    # Take screenshot
    screenshot = take_screenshot("green_button_detection")
    if not screenshot:
        return None
    
    # Convert to numpy array for OpenCV
    img = np.array(screenshot)
    img_bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    
    # Define green color ranges for the Create button (bg-green-700)
    green_ranges = [
        # Dark green (bg-green-700)
        (np.array([60, 100, 50]), np.array([80, 255, 150]), "dark_green"),
        # Medium green
        (np.array([50, 80, 80]), np.array([90, 255, 200]), "medium_green"),
        # Hover green (bg-green-800) - darker
        (np.array([55, 120, 40]), np.array([75, 255, 120]), "hover_green")
    ]
    
    button_candidates = []
    
    for lower, upper, green_type in green_ranges:
        print(f"🔍 Searching for {green_type} buttons...")
        
        # Create mask for this green range
        mask = cv2.inRange(img_hsv, lower, upper)
        
        # Apply morphological operations to clean up
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        for contour in contours:
            area = cv2.contourArea(contour)
            
            # Filter by size - Create button should be reasonably sized
            if 1000 < area < 20000:
                x, y, w, h = cv2.boundingRect(contour)
                
                # Check aspect ratio - button should be wider than tall or square-ish
                aspect_ratio = w / h
                if 0.8 <= aspect_ratio <= 3.0 and w > 60 and h > 30:
                    # ADJUSTED: Move coordinates up by ~37 pixels (1cm)
                    center_x = x + w // 2
                    center_y = y + h // 2 - 37  # Move up by 1cm
                    
                    button_candidates.append({
                        'position': (center_x, center_y),
                        'area': area,
                        'bounds': (x, y, w, h),
                        'green_type': green_type,
                        'aspect_ratio': aspect_ratio
                    })
    
    # Sort by area (larger buttons first)
    button_candidates.sort(key=lambda x: x['area'], reverse=True)
    
    print(f"🎯 Found {len(button_candidates)} green button candidates (adjusted +1cm up)")
    
    return button_candidates

def find_create_by_coordinates():
    """Find Create button by trying common coordinate positions (adjusted up by 1cm)"""
    print("📍 Method 2: Trying common Create button positions (adjusted +1cm up)...")
    
    # Get screen size
    screen_width, screen_height = pyautogui.size()
    
    # ADJUSTED: All positions moved up by ~37 pixels (1cm)
    # Original positions adjusted upward
    possible_positions = [
        # Center-left area (moved up)
        (screen_width // 3, screen_height // 2 - 37),
        (screen_width // 3, screen_height // 2 - 87),  # 50 + 37
        (screen_width // 3, screen_height // 2 + 13),  # 50 - 37
        
        # Center area (moved up)
        (screen_width // 2, screen_height // 2 - 37),
        (screen_width // 2, screen_height // 2 - 87),
        (screen_width // 2, screen_height // 2 + 13),
        
        # Left side positions (all moved up by 37px)
        (300, 313), (300, 363), (300, 413),  # 350-37, 400-37, 450-37
        (400, 313), (400, 363), (400, 413),
        (500, 313), (500, 363), (500, 413),
        
        # Based on your screen size (adjusted up)
        (735, 313), (735, 363), (650, 313), (800, 313),  # 350-37, 400-37
        
        # Additional higher positions
        (735, 280), (735, 250), (650, 280), (800, 280),
        (600, 313), (700, 313), (800, 363), (900, 313)
    ]
    
    print(f"📍 Testing {len(possible_positions)} adjusted coordinate positions...")
    return possible_positions

def test_click_position(x, y, description=""):
    """Test clicking at a specific position"""
    print(f"🎯 Testing position ({x}, {y}) {description}")
    
    # Move mouse to position smoothly
    current_x, current_y = pyautogui.position()
    pyautogui.moveTo(x, y, duration=random.uniform(0.5, 1.0))
    human_delay(0.3, 0.7)
    
    # Take screenshot at this position
    take_screenshot(f"position_test_{x}_{y}")
    
    # Ask user if this looks like the Create button
    response = input(f"Is the mouse over the green 'Create' button? (y/n/s=skip): ").lower().strip()
    
    if response == 'y':
        print("✅ Found Create button! Clicking...")
        pyautogui.click()
        human_delay(2, 3)
        return True
    elif response == 's':
        print("⏭️  Skipping to next method...")
        return "skip"
    else:
        print("❌ Not the right position, trying next...")
        return False

def smart_click_create_button():
    """Intelligently find and click the Create button (with adjusted coordinates)"""
    print("🤖 SMART CREATE BUTTON DETECTION (ADJUSTED +1CM UP)")
    print("=" * 55)
    
    # Method 1: Color-based detection (adjusted)
    green_buttons = find_green_create_button()
    
    if green_buttons:
        print(f"🎨 Found {len(green_buttons)} green button candidates")
        
        # Test the most promising candidates
        for i, button in enumerate(green_buttons[:5]):  # Test top 5 candidates
            x, y = button['position']
            description = f"(Area: {button['area']}, Type: {button['green_type']})"
            
            result = test_click_position(x, y, description)
            if result == True:
                return True
            elif result == "skip":
                break
    
    # Method 2: Coordinate-based detection (adjusted)
    print("\n📍 Trying coordinate-based detection (adjusted positions)...")
    coordinate_positions = find_create_by_coordinates()
    
    for i, (x, y) in enumerate(coordinate_positions):
        if i >= 12:  # Test more positions since they're adjusted
            break
            
        result = test_click_position(x, y, f"(Adjusted coordinate {i+1})")
        if result == True:
            return True
        elif result == "skip":
            break
    
    # Method 3: Manual positioning
    print("\n👆 Manual positioning method...")
    print("Move your mouse over the green 'Create' button and press Enter")
    input("Press Enter when mouse is positioned over Create button...")
    
    x, y = pyautogui.position()
    print(f"📍 Manual position: ({x}, {y})")
    
    # Save this position for future use
    with open("data/create_button_position.txt", "w") as f:
        f.write(f"{x},{y}")
    
    pyautogui.click(x, y)
    human_delay(2, 3)
    
    print("✅ Create button clicked using manual positioning!")
    return True

def verify_create_click_success():
    """Verify that clicking Create button was successful"""
    print("🔍 Verifying Create button click was successful...")
    
    # Take screenshot after click
    take_screenshot("after_create_click")
    
    print("👀 Please check if clicking Create worked:")
    print("- Did a modal/popup appear?")
    print("- Did the page change or show new options?")
    print("- Can you see 'Generate' or email options now?")
    
    while True:
        response = input("Did clicking Create work successfully? (y/n): ").lower().strip()
        if response == 'y':
            print("✅ Create button click was successful!")
            return True
        elif response == 'n':
            print("❌ Create button click failed")
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no")

def main():
    """Main function for Step 2 (Adjusted)"""
    print("🚀 STEP 2: CLICK CREATE BUTTON (ADJUSTED +1CM UP)")
    print("=" * 55)
    print("This script will:")
    print("1. Find the green 'Create' button using AI detection")
    print("2. Try coordinates adjusted 1cm higher than normal")
    print("3. Click the Create button")
    print("4. Verify the click was successful")
    print()
    print("📏 ADJUSTMENT: All coordinates moved up by ~37 pixels (1cm)")
    print("⚠️  SAFETY: Move mouse to top-left corner to emergency stop")
    
    # Countdown
    print()
    for i in range(3, 0, -1):
        print(f"Starting in {i} seconds...")
        time.sleep(1)
    
    print("\n🔥 Starting Create button detection (adjusted positions)...")
    
    try:
        # Find and click Create button
        if smart_click_create_button():
            # Verify success
            if verify_create_click_success():
                print("\n🎉 SUCCESS! Create button clicked successfully!")
                print("=" * 50)
                print("✅ Create button detected and clicked (adjusted position)")
                print("✅ Page responded to click")
                print("📸 Screenshots saved for verification")
                print()
                print("🔄 Ready for next step: Click Generate button")
                print("=" * 50)
            else:
                print("\n⚠️  Create button was clicked but verification failed")
                print("The button might have worked - check the page manually")
        else:
            print("\n❌ Failed to find and click Create button")
            print("Try adjusting coordinates further if needed")
    
    except pyautogui.FailSafeException:
        print("\n❌ EMERGENCY STOP: Mouse moved to top-left corner")
    
    except KeyboardInterrupt:
        print("\n❌ INTERRUPTED: User pressed Ctrl+C")
    
    except Exception as e:
        print(f"\n❌ UNEXPECTED ERROR: {e}")
        take_screenshot("error_state")

if __name__ == "__main__":
    main()
EOF
