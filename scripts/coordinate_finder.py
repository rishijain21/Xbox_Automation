#!/usr/bin/env python3
"""
🧭 Coordinate Finder Tool - Using pyautogui (cross-platform)
Find exact coordinates for any UI element on screen
"""

import pyautogui
import time
import json
from datetime import datetime

# Safety settings
pyautogui.FAILSAFE = True

class CoordinateFinder:
    def __init__(self):
        self.coordinates = {}
        self.running = True
    
    def display_instructions(self):
        """Show instructions for coordinate finding"""
        print("🧭 COORDINATE FINDER TOOL")
        print("=" * 50)
        print("Instructions:")
        print("📍 Move your mouse over any UI element")
        print("⌨️  Press SPACEBAR to capture coordinates")
        print("🏷️  You'll be asked to name the element")
        print("💾 Coordinates are saved automatically")
        print("❌ Press 'q' + Enter to quit")
        print("🛑 Move mouse to top-left corner for emergency stop")
        print()
        print("Screen size:", pyautogui.size())
        print("=" * 50)
    
    def capture_coordinate(self, element_name):
        """Capture current mouse position"""
        x, y = pyautogui.position()
        
        # Save coordinate
        self.coordinates[element_name] = {
            "x": x,
            "y": y,
            "timestamp": datetime.now().isoformat()
        }
        
        print(f"✅ Captured '{element_name}': X={x}, Y={y}")
        
        # Save to file immediately
        self.save_coordinates()
        
        return x, y
    
    def save_coordinates(self):
        """Save coordinates to file"""
        try:
            import os
            os.makedirs("data", exist_ok=True)
            
            # Save as JSON
            with open("data/captured_coordinates.json", "w") as f:
                json.dump(self.coordinates, f, indent=2)
            
            # Save as readable text
            with open("data/captured_coordinates.txt", "w") as f:
                f.write("# Captured Coordinates\n")
                f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                for name, coord in self.coordinates.items():
                    f.write(f"{name}={coord['x']},{coord['y']}\n")
            
            print(f"💾 Saved {len(self.coordinates)} coordinates to data/")
            
        except Exception as e:
            print(f"⚠️ Error saving coordinates: {e}")
    
    def show_current_position(self):
        """Show current mouse position in real-time"""
        try:
            while self.running:
                x, y = pyautogui.position()
                print(f"\rMouse Position: X={x:4d}, Y={y:4d} | Press SPACEBAR to capture, 'q' to quit", 
                      end="", flush=True)
                
                # Check for spacebar press (manual detection)
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            self.running = False
    
    def interactive_coordinate_finder(self):
        """Interactive coordinate finding session"""
        print("🎯 INTERACTIVE COORDINATE FINDER")
        print("=" * 40)
        print("How to use:")
        print("1. Move mouse over the element you want")
        print("2. Note the coordinates shown below")
        print("3. Press Enter to capture that position")
        print("4. Enter a name for the element")
        print("5. Repeat for more elements")
        print()
        
        while True:
            try:
                # Show current position
                x, y = pyautogui.position()
                print(f"\n📍 Current Position: X={x}, Y={y}")
                
                # Wait for user input
                action = input("Press Enter to capture this position, or 'q' to quit: ").strip()
                
                if action.lower() == 'q':
                    break
                
                # Capture coordinate
                element_name = input("Enter name for this element: ").strip()
                
                if element_name:
                    self.capture_coordinate(element_name)
                    print(f"✅ Saved '{element_name}' at ({x}, {y})")
                
            except KeyboardInterrupt:
                break
        
        print(f"\n📋 Captured {len(self.coordinates)} coordinates")
        self.show_summary()
    
    def show_summary(self):
        """Show summary of captured coordinates"""
        if not self.coordinates:
            print("No coordinates captured")
            return
        
        print("\n📊 CAPTURED COORDINATES SUMMARY")
        print("=" * 40)
        
        for name, coord in self.coordinates.items():
            print(f"📍 {name}: X={coord['x']}, Y={coord['y']}")
        
        print("=" * 40)
        print(f"💾 All coordinates saved to data/ folder")
    
    def test_coordinates(self):
        """Test captured coordinates by clicking them"""
        if not self.coordinates:
            print("❌ No coordinates to test")
            return
        
        print("\n🧪 COORDINATE TESTING")
        print("=" * 30)
        
        for name, coord in self.coordinates.items():
            x, y = coord['x'], coord['y']
            
            test = input(f"Test click '{name}' at ({x}, {y})? (y/n): ")
            
            if test.lower() == 'y':
                print(f"🎯 Moving to {name}...")
                pyautogui.moveTo(x, y, duration=1)
                time.sleep(0.5)
                
                confirm = input(f"Click at ({x}, {y})? (y/n): ")
                if confirm.lower() == 'y':
                    pyautogui.click(x, y)
                    print(f"✅ Clicked {name}")
                    time.sleep(1)

def find_smailpro_coordinates():
    """Specific function to find SmailPro coordinates"""
    finder = CoordinateFinder()
    
    print("🧭 SMAILPRO COORDINATE FINDER")
    print("=" * 40)
    print("We need to find coordinates for:")
    print("1. 🔘 Create button")
    print("2. 🔄 Generate button") 
    print("3. 📧 Email display area")
    print("4. 📋 Copy button (if exists)")
    print()
    print("Navigate to SmailPro first, then use this tool")
    
    # Predefined elements to find
    elements_to_find = [
        "create_button",
        "generate_button", 
        "email_area",
        "copy_button"
    ]
    
    for element in elements_to_find:
        print(f"\n🎯 Finding: {element}")
        print(f"Move mouse over the {element} and press Enter")
        
        try:
            input("Press Enter when mouse is positioned correctly...")
            x, y = pyautogui.position()
            
            finder.capture_coordinate(element)
            print(f"✅ Captured {element}: ({x}, {y})")
            
        except KeyboardInterrupt:
            break
    
    finder.show_summary()
    
    # Ask if user wants to test
    test = input("\nTest the captured coordinates? (y/n): ")
    if test.lower() == 'y':
        finder.test_coordinates()
    
    return finder.coordinates

def main():
    """Main coordinate finder menu"""
    print("🧭 PYAUTOGUI COORDINATE FINDER")
    print("=" * 40)
    print("Choose an option:")
    print("1. 🎯 Interactive coordinate finder")
    print("2. 📧 SmailPro specific finder") 
    print("3. 📍 Real-time position viewer")
    print("4. 🧪 Test existing coordinates")
    print()
    
    choice = input("Enter choice (1-4): ").strip()
    
    finder = CoordinateFinder()
    
    if choice == "1":
        finder.interactive_coordinate_finder()
    
    elif choice == "2":
        coords = find_smailpro_coordinates()
        
        # Generate code snippet
        if coords:
            print("\n💻 CODE SNIPPET:")
            print("=" * 30)
            for name, coord in coords.items():
                print(f"{name}_x, {name}_y = {coord['x']}, {coord['y']}")
    
    elif choice == "3":
        print("📍 Real-time position viewer")
        print("Move mouse around - coordinates shown below")
        print("Press Ctrl+C to stop")
        finder.show_current_position()
    
    elif choice == "4":
        # Load existing coordinates
        try:
            with open("data/captured_coordinates.json", "r") as f:
                finder.coordinates = json.load(f)
            
            finder.test_coordinates()
        except FileNotFoundError:
            print("❌ No saved coordinates found")
    
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()
