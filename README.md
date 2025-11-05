

```markdown
# 🎮 Xbox Automation System

> **Fully Automated Xbox Account Creation using Python, PyAutoGUI & SmailPro**

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)
![Automation](https://img.shields.io/badge/Automation-Full-green.svg)
![License](https://img.shields.io/badge/License-Educational%20Use%20Only-red.svg)



## 🚀 Overview

The **Xbox Automation System** is a Python-based project that automates the complete Xbox account creation process — from temporary email generation to OTP verification and profile setup — **without any manual input**.  

It demonstrates advanced **UI automation**, **timing control**, and **screen interaction** using `PyAutoGUI` and is ideal for **educational and testing purposes**.

---

## 🧠 Core Stack

| Component | Purpose |
|------------|----------|
| 🐍 **Python 3.7+** | Base programming language |
| 🖱️ **PyAutoGUI** | Mouse & keyboard automation |
| 📋 **Pyperclip** | Clipboard handling |
| 🖼️ **Pillow (PIL)** | Screenshot capture |
| 📧 **SmailPro** | Temporary email generation |

---

## ✨ Key Features

- 🔄 **End-to-End Automation:** Handles the entire signup flow automatically  
- 📧 **Temp Email Integration:** Auto-creates Gmail addresses via SmailPro  
- 📱 **OTP Extraction:** Automatically reads and inputs verification codes  
- 🎂 **Profile Setup:** Fills in user details and date of birth  
- 🧩 **Debug Tools:** Screenshots and session logs for each step  
- 🚨 **Failsafe Mode:** Move the mouse to the top-left corner to stop execution  

---

## 🗂️ Project Structure

```

XBox_Automation/
├── README.md
├── LICENSE
├── requirements.txt
├── scripts/
│   └── updated_xbox_automation_with_birthdate.py
│   ├── complete_xbox_automation.py
│   ├── coordinate_finder.py
│   ├── full_automation.py
│   ├── smailpro_automation.py
│   ├── step1_browser_navigation.py
│   ├── step2_click_create_button.py
│   ├── step_by_step.py
│   ├── step_by_step_organized.py
│   └── test_automation.py
├── data/
│   ├── generated_email.txt
│   ├── otp_code.txt
│   └── session_logs.txt
└── screenshots/
└── debug/
├── smailpro_loaded_*.png
├── otp_selected_*.png
└── birthdate_completed_*.png

````

---

## ⚡ Quick Start

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/rishijain/XBox_Automation.git
cd XBox_Automation
````

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Automation

```bash
python scripts/step2_click_create_button.py 
```

---

## ⚙️ Configuration

### 🐢 Adjust Delay (for slower systems)

In the main script:

```python
BASE_DELAY = 1.5
EXTRA_DELAY = 2.5
```

### 🎂 Change Birth Year

```python
pyautogui.write('1998')  # Adjust birth year in step12_complete_birthdate()
```

### 📍 Find Your Screen Coordinates

```python
import pyautogui, time
print("Move mouse to target within 5s...")
time.sleep(5)
print(pyautogui.position())
```

---

## 🧩 Debugging & Logs

All runtime data is stored for debugging:

* 🧾 `data/session_logs.txt` → Step-by-step activity log
* 📧 `data/generated_email.txt` → Last created temp email
* 🖼️ `screenshots/debug/` → Captured images for each stage

---

## ⚖️ License

```
MIT License (Modified for Educational Use)

Copyright (c) 2025 Rishi Jain

Permission is granted for educational and research purposes only.
Commercial use, resale, or mass account generation is prohibited.
```

---

## 👨‍💻 Author

**Rishi Jain**
🚀 Full Stack & Automation Engineer
🔗 [GitHub](https://github.com/rishijain)
📅 *Project Start: November 2025*

---

## 🌟 Support

If you find this project useful:

* ⭐ **Star** the repository
* 🪄 Fork and customize it
* 🐛 Report issues via [GitHub Issues](https://github.com/rishijain/XBox_Automation/issues)

---

## 🔮 Roadmap

* 🌐 Multi-browser support (Firefox, Safari)
* 📱 Mobile automation support
* 🧠 AI-based element recognition
* 🧩 GUI setup for coordinate calibration

---

**🎮 Xbox Automation System**
*“Automate responsibly. Learn endlessly.”*
📅 *Last Updated: November 2025*

```


