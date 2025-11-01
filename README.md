# 📚 Library Management System (LMS)

## 🖥️ Project Overview
The **Library Management System (LMS)** is a web-based application developed using **Python** and **Django**.  
This system helps efficiently manage books and track the books issued to students.  
It provides a simple and user-friendly admin interface to handle all library-related activities digitally.

---

## ⚙️ Features

### 🪶 Book Management
- Add, edit, and update books with details such as **Title**, **Author**, **Available Copies**, and **Total Copies**.
- Search books easily by title or author name.

### 📘 Book Issue Management
- Assign or issue books to registered student users.
- Track issued books with **Issue Date** and **Due Date**.
- Displays **Return Status** using color indicators:
  - ✅ **Green** → Returned  
  - ❌ **Red** → Pending  
- Admin can mark selected books as **Returned** or **Pending** directly from the panel.

### 🧭 Admin Interface
- Powerful **Django Admin Panel** for managing all records.
- Supports search, filtering, and inline editing for better usability.
- Secure authentication system for admin and user management.

---

## 🛠️ Technologies Used

| Technology | Description |
|-------------|-------------|
| **Python** | Core backend logic |
| **Django** | Web framework for rapid development |
| **SQLite** | Lightweight database used for local storage |
| **HTML/CSS (Django Templates)** | Used in admin panel interface |

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/lms_django.git
