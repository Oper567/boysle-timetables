# Horizon Business & Social Sciences - Timetable Management System

A standalone, simple Django timetable web application fulfilling all Question 1 requirements.

## 🚀 How to Run
```bash
# 1. Enter this project folder
cd person3_timetable

# 2. Run the development server
python manage.py runserver
```
Then visit: **http://127.0.0.1:8000/**

## 🔐 Admin Credentials
- **Username:** `admin3`
- **Password:** `password123`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

## 📋 Features Aligned with Question 1
a. Weekly Timetable (Monday through Friday)  
b. Displays Course Code, Course Title, Venue, Day, Time  
c. Administrator can Add, Edit, Delete entries  
d. Venue Scheduling Conflict Prevention: Blocks double-booking the same venue at overlapping times  
e. Filtering by Department and Academic Level  

## 🧪 Run Tests
```bash
python manage.py test timetable
```
