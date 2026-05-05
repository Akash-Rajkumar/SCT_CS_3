# 🔐 Password Strength Checker (Task 03)

🚀 Built as part of my Cybersecurity Internship at SkillCraft Technology

---

## 📌 Overview

This project is a Python-based application that evaluates the **strength of a password** based on essential security criteria.

It provides real-time feedback to help users create **stronger and more secure passwords**, reducing vulnerability to brute-force and guessing attacks.

---

## ✨ Features

* 🔍 Analyze password strength instantly
* 🔒 Checks for multiple security criteria
* 📊 Visual strength indicator (progress bar)
* 🖥️ Modern GUI using CustomTkinter
* 👁️ Password masking for privacy

---

## 🧠 How It Works

The password is evaluated based on the following criteria:

```text
✔ Minimum length (≥ 8 characters)
✔ Presence of uppercase letters (A–Z)
✔ Presence of lowercase letters (a–z)
✔ Presence of numbers (0–9)
✔ Presence of special characters (!@#$%^&*)
```

### 🧮 Scoring System

Each condition adds 1 point:

```text
Score = 0 to 5
```

### 🎯 Strength Levels

```text
0–2 → Weak ❌
3–4 → Medium ⚠️
5   → Strong 🔥
```

---

## 🧪 Example

```text
Password: Akash@123

✔ Length ≥ 8
✔ Uppercase
✔ Lowercase
✔ Numbers
✔ Special Characters

Score: 5 → Strong 🔥
```

---

## 💻 Tech Stack

* **Python**
* **CustomTkinter (GUI)**
* **Regex (Pattern Matching)**

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/akashrajkumar1001/SCT_CS_3.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd SCT_CS_3
```

### 3️⃣ Install Dependencies

```bash
python3 -m pip install customtkinter
```

### 4️⃣ Run the Application

```bash
python main.py
```

---

## 📸 Demo

![App Screenshot](screenshot.png)

---

## 📈 Future Improvements

* ⚡ Real-time strength checking (as user types)
* 👁️ Show/Hide password toggle
* 💡 Password improvement suggestions
* 🌐 Convert into a web-based tool
* 🔐 Integrate with password breach APIs

---

## 🔐 Key Learnings

* Understanding password security principles
* Implementing validation using regex
* Designing user-friendly security tools
* Visualizing security strength with UI elements

---

## 👨‍💻 Author

**Akash Rajkumar**
