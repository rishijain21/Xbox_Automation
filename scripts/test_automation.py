#!/usr/bin/env python3
"""
Test script to verify PyAutoGUI setup and permissions
"""

import pyautogui
import time

def test_basic_functionality():
    print("🧪 Testing PyAutoGUI Basic Functionality")
    print("=" * 40)
    
    # Test 1: Get screen size
    screen_size = pyautogui.size()
    print(f"✅ Screen size: {screen_size}")
    
    # Test 2: Get current mouse position
    mouse_pos = pyautogui.position()
    print(f"✅ Mouse position: {mouse_pos}")
    
    # Test 3: Take screenshot (this will test screen recording permissions)
    try:
        screenshot = pyautogui.screenshot()
        print("✅ Screenshot captured successfully")
    except Exception as e:
        print(f"❌ Screenshot failed: {e}")
        print("⚠️  You need to grant Screen Recording permissions")
        return False
    
    print("\n🎉 All basic tests passed!")
    print("\n⚠️  Next: We need to set up macOS permissions")
    return True

if __name__ == "__main__":
    test_basic_functionality()
