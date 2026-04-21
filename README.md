# 🎮 Xbox Automation System

> A Python-based automation project built while exploring UI automation, screen interaction & OTP handling

![Python](https://img.shields.io/badge/Python-3.7+-blue?style=flat-square&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey?style=flat-square&logo=apple)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Automation-green?style=flat-square)
![Purpose](https://img.shields.io/badge/Purpose-Learning%20%26%20Exploration-orange?style=flat-square)

---

## 📌 About The Project

This project was built as a **personal learning exploration** into Python automation. The goal was to understand how UI automation works — including mouse/keyboard control, screen interaction, clipboard handling, and OTP extraction — using `PyAutoGUI` and related libraries.

> 🧪 **Type:** Personal Learning Project
> 🎯 **Goal:** Explore Python UI automation concepts
> 📅 **Built:** November 2025

---

## 🧠 What I Learned

- How **PyAutoGUI** controls mouse & keyboard programmatically
- Managing **timing & delays** for reliable screen automation
- **Clipboard handling** with Pyperclip
- **Screenshot capture** with Pillow for debugging automation flows
- Structuring modular Python automation scripts
- Reading & parsing dynamic data (OTP codes, emails) from the screen

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

| Library | Purpose |
|---|---|
| **PyAutoGUI** | Mouse & keyboard automation |
| **Pyperclip** | Clipboard read/write |
| **Pillow (PIL)** | Screenshot capture & image processing |
| **SmailPro** | Temporary email generation |

---

## 📁 Project Structure

```
Xbox_Automation/
│
├── main.py                         # Entry point
├── requirements.txt                # Dependencies
├── setup.py                        # Setup config
│
├── scripts/
│   ├── step1_browser_navigation.py
│   ├── step2_click_create_button.py
│   ├── smailpro_automation.py
│   ├── coordinate_finder.py
│   └── full_automation.py
│
├── data/
│   ├── generated_email.txt         # Temp email log
│   ├── otp_code.txt                # OTP log
│   └── session_logs.txt            # Step-by-step activity log
│
└── screenshots/debug/              # Captured frames for debugging
```

---

## ✨ Key Concepts Explored

- 🖱️ **UI Automation** — controlling browser interactions without manual input
- ⏱️ **Timing Control** — handling delays for real-world screen state changes
- 📋 **Clipboard Automation** — reading & writing data programmatically
- 🖼️ **Debug Screenshots** — capturing screen state at each automation step
- 🚨 **Failsafe Handling** — graceful stops to prevent runaway automation

---

## ⚙️ Configuration Explored

```python
# Adjusting delays for system speed
BASE_DELAY = 1.5
EXTRA_DELAY = 2.5

# Finding screen coordinates
import pyautogui, time
time.sleep(5)
print(pyautogui.position())
```

---

## 🔮 Concepts to Explore Further

- [ ] Multi-browser support (Firefox, Safari)
- [ ] AI-based element recognition
- [ ] GUI setup for coordinate calibration
- [ ] Integration with Selenium for web automation

---

## 👨‍💻 Author

**Rishi Jain** — Software Developer at Infosys

[![LinkedIn](https://img.shields.io/badge/LinkedIn-rishi--jainn-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/rishi-jainn/)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-orange?style=flat-square&logo=github)](https://rishijain21.github.io/rishi-jain/)
[![GitHub](https://img.shields.io/badge/GitHub-rishijain21-black?style=flat-square&logo=github)](https://github.com/rishijain21)

---

<p align="center"><em>"Always exploring, always learning."</em> — <strong>Rishi Jain</strong></p>
