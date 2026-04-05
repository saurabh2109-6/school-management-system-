# School Management System

A premium, modern, and fully responsive **School Management System** built with **Django**. This project features a sophisticated UI with glassmorphism, smooth animations, and a robust multi-portal backend for Admin, Teachers, and Students.

## 🚀 UI Showcase

### Homepage
![Home](screenshots/home.png)

### About Us
![About](screenshots/about.png)

### Academics
![Academics](screenshots/academics.png)

### Contact Us
![Contact](screenshots/contact.png)

---

## 🔐 Backend & Portals Showcase

The system features three distinct portals, each with a specialized dashboard maintaining the premium design language.

### Admin Dashboard
![Admin Dashboard](screenshots/admin_dashboard.png)
*Centralized management for students, teachers, classes, and site-wide notifications.*

### Teacher Portal
![Teacher Portal](screenshots/teacher_portal.png)
*Faculty interface for tracking attendance, managing study materials, and updating profiles.*

### Student Portal
![Student Portal](screenshots/student_portal.png)
*Personalized learner dashboard for accessing academic resources and monitoring daily attendance.*

---

## 🛠️ Backend Architecture & Explanations

The project is structured using a **multi-app architecture** to ensure modularity and scalability.

### 1. `SMSmyapp` (Core Public App)
Handles the main landing page and public-facing informational pages.
- **Views**: Manages the homepage, about section, academics, and contact pages.
- **Models**: 
  - `enquiry`: Captures lead information from the contact form.
  - `AdminLogin`: Stores dedicated admin credentials.

### 2. `adminapp` (Management Portal)
The central hub for school administrators to oversee operations.
- **Portals**: Manage Students, Teachers, Classes, and Subjects.
- **Features**: 
  - **Student/Teacher Registration**: Full CRUD operations for pupil and faculty profiles.
  - **Global Notifications**: A system to broadcast news and events that appear as a scrolling ticker on the homepage.
  - **Attendance Overview**: Monitor presence across all classes.

### 3. `teacherapp` (Faculty Portal)
Empowers teachers with tools to manage their classrooms.
- **Attendance**: Daily roll-call system for assigned students.
- **SLM (Student Learning Material)**: Upload academic resources, assignments, and study guides.
- **Announcements**: Post class-specific updates.

### 4. `studentapp` (Learner Portal)
A personalized dashboard for students to track their academic journey.
- **Dashboard**: View daily attendance status and news alerts.
- **Learning Hub**: Access and download study materials uploaded by teachers.

---

## 🏗️ Tech Stack

- **Backend**: Django 5.x (Python)
- **Frontend**: 
  - **CSS**: Vanilla CSS with custom modern variables.
  - **Framework**: Bootstrap 5.3.3 (for grid and components).
  - **Animations**: AOS (Animate On Scroll) and custom keyframes.
- **Database**: SQLite3 (Development-ready).
- **Icons**: Font Awesome 6.6.0.
- **Fonts**: Space Grotesk & Inter (via Google Fonts).

---

## ⚙️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/saurabh2109-6/school-management-system-.git
   ```

2. **Navigate to the project**:
   ```bash
   cd SchoolManagementSystem/SMS
   ```

3. **Install Dependencies**:
   ```bash
   pip install django
   ```

4. **Run Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Start the Server**:
   ```bash
   python manage.py runserver
   ```

---

*Designed and Developed by Saurabh Chakarvarti*
