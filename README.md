# 🎓 Student Management System (Django)

A complete Student Management System built with Django.  
This project allows admin users to manage student records including personal details, department, and profile images.

---

## 🚀 Project Overview

This system is developed using Django framework.  
It provides a simple and clean admin interface to:

- Add new students
- Update student information
- Delete student records
- Upload and view student profile images
- Filter students by department
- Search students by name, student ID, email, or phone

---

## 🛠️ Technologies Used

- Python 3.14
- Django 6
- SQLite3
- HTML (Django Admin)
- Git & GitHub

---

## 📂 Project Structure

```
Class-36/
│
├── accounts/              # Main app for student management
│   ├── models.py          # Student model
│   ├── admin.py           # Admin customization
│   ├── views.py
│   ├── migrations/
│
├── core/                  # Project settings folder
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│
├── media/                 # Uploaded student images
├── db.sqlite3             # Database file (ignored in production)
├── manage.py
├── requirements.txt
└── .gitignore
```

---

## 🧩 Features

✔ Add Student  
✔ Update Student  
✔ Delete Student  
✔ Upload Student Image  
✔ Image opens in new tab  
✔ Department filtering  
✔ Search functionality  
✔ Clean Admin Panel  

---

## 🗃️ Student Model Fields

- name
- student_id
- date_of_birth
- department
- email
- phone
- address
- images

---

## ⚙️ Installation Guide

### 1️⃣ Clone the repository

```bash
git clone https://github.com/officialontar/Class-36.git
cd Class-36
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

### 3️⃣ Activate virtual environment

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 4️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Run migrations

```bash
python manage.py migrate
```

### 6️⃣ Create superuser

```bash
python manage.py createsuperuser
```

### 7️⃣ Run server

```bash
python manage.py runserver
```

Open in browser:
```
http://127.0.0.1:8000/admin/
```

---

## 📸 Screenshot

(Add your admin panel screenshot here)

Example:
```
![Admin Screenshot](screenshot.png)
```

---

## 🔐 Notes

- MEDIA files are stored inside `media/` folder.
- `.env`, `db.sqlite3`, and `venv/` are ignored using `.gitignore`.
- This project is for learning and practice purposes.

---

## 👨‍💻 Author

**MD. Anisujjaman Ontar**  
📧 Email: officialontar@gmail.com
🌐 GitHub: https://github.com/officialontar  

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
