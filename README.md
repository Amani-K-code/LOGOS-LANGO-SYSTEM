# 📘 Lango QR Check-In / Check-Out System

## Overview

**Lango** is a starter **QR-based staff check-in and check-out system** designed for **Logos Christian School**.
The current version focuses on **generating unique QR codes for staff members** using their **name and role**.

This project is intentionally simple and modular — it is meant to be **extended into a fully automated attendance, access control, and staff tracking system** in the future.

---

## 🎯 Purpose of the System

* Digitize staff identification using QR codes
* Prepare groundwork for automated:

  * Staff check-in / check-out
  * Attendance tracking
  * Time logging
  * Role-based access control
* Reduce manual registers and paperwork

> ⚠️ **Note:** This is a *starter system*. QR scanning, database storage, timestamps, and analytics are **planned future upgrades**.

---

## 🧩 Current Features

* Simple and clean **Tkinter GUI**
* Generates a **QR Code** from:

  * Staff Name
  * Staff Role
* Automatically saves QR code as an image file
* School branding support (logo)
* Cross-platform (Windows & Linux)

---

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter** (GUI)
* **qrcode** (QR generation)
* **Pillow (PIL)** (Image handling)

---

## 📂 Project Structure

```
Lango-System/
│
├── main.py
├── scs-logo-removebg-preview.png
├── README.md
└── venv/
```

---

## ⚙️ Installation Guide

### 1️⃣ Ensure Python is Installed

Check Python version:

```bash
python3 --version
```

Recommended: **Python 3.8+**

---

## 🐧 Ubuntu (Linux) Setup

### Step 1: Install Required System Packages

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip -y
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

```bash
source venv/bin/activate
```

You should now see `(venv)` in your terminal.

### Step 4: Install Python Libraries

```bash
pip install qrcode pillow
```

---

## 🪟 Windows Setup

### Step 1: Install Python

* Download from: [https://www.python.org](https://www.python.org)
* ✅ Ensure **"Add Python to PATH"** is checked during installation

### Step 2: Create Virtual Environment

```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment

```powershell
venv\Scripts\activate
```

### Step 4: Install Required Libraries

```powershell
pip install qrcode pillow
```

---

## ▶️ Running the Application

After activating the virtual environment:

```bash
python lango.py
```

The GUI window will open automatically.

---

## 🧑‍🏫 How to Use the Lango System

1. Launch the application
2. Enter **Staff Name**
3. Enter **Staff Role**
4. Click **Generate Staff QR Code**
5. QR code is saved automatically in the project folder

📌 Example output file:

```
JOHN_DOE_QR.png
```

---

## 🔮 Planned Future Enhancements

* QR **scanner integration**
* Automatic **check-in / check-out timestamps**
* **Database integration** (MySQL / SQLite)
* Admin dashboard
* Attendance reports & analytics
* Cloud-based syncing
* Student version
* Mobile app support

---

## 🧠 Why the Name “Lango”?

**Lango (Kiswahili)** implies:

* Observation
* Tracking
* Awareness
* Order

Perfect for a system that **monitors presence and movement**.

---

## 👨‍💻 Author

**Amani Koros**
Junior Full Stack Developer

---

## 📄 License

This project is open for educational and institutional development purposes.

---

✅ *Lango is not just a system — it’s a foundation.*
