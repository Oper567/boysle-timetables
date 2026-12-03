# Nova Health Sciences - Class Timetable Management System

A modern, mobile-first Django web application designed for students and administrators of the Nova Institute of Health & Medical Sciences.

---

## 🌐 Live Vercel Deployment
👉 **Public Timetable:** [https://person4timetable.vercel.app](https://person4timetable.vercel.app)  
👉 **Django Admin Console:** [https://person4timetable.vercel.app/admin/](https://person4timetable.vercel.app/admin/)

---

## 🔐 Administrator Access
- **Username:** `admin4`
- **Password:** `password123`

---

## 🎨 Unique Style & Layout Features
- **Modern App Shell Layout:** Dark Slate (`#090d16`) & Electric Cyan (`#06b6d4`) high-contrast theme.
- **Horizontal Day Selector Tabs:** Sleek swipeable/clickable day tabs (Monday to Friday) with live lecture counts.
- **Dual-Mode Layout Switcher:** Instant toggle between **Daily Tab View** and **Full Week Schedule View**.
- **Timeline Event Cards:** Each class is styled as a modern card featuring time range badges, venue location tags, and department pills.
- **Mobile Floating Action Button (FAB):** Quick thumb-accessible button for scheduling on phones.

---

## 📋 Features Aligned with Question 1
- **a. Weekly Timetable:** Monday through Friday schedule.
- **b. Complete Class Details:** Displays Course Code, Course Title, Lecture Venue, Day of the Week, and Start/End Time.
- **c. Administrator Controls:** Allows administrators to **Add**, **Edit**, and **Delete** timetable entries via both web forms and the Django Admin panel.
- **d. Venue Conflict Prevention:** Strictly enforces that no two classes can share the same venue at overlapping times: `(start_time < existing.end_time AND end_time > existing.start_time)`.
- **e. Filtering:** Filters by Department (Medicine, Pharmacy, Nursing, Medical Lab Science) and Level (100–500), plus keyword search.

---

## 🚀 How to Run Locally
```bash
# 1. Enter folder
cd person4_timetable

# 2. Run local server
python manage.py runserver
```
Visit: `http://127.0.0.1:8000/`

---

## 📄 Defense Manual
A customized defense guide is included:
[Defense_Guide_Person4.pdf](Defense_Guide_Person4.pdf)
