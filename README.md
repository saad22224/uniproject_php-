# Simple Announcement Board System - Project Report

## Overview
This is a simple web application built using native PHP and MySQL. It allows users to register, log in, and manage announcements. The system supports two roles: **User** and **Admin**.

## Features Implemented
- **Registration & Login**: Secure user authentication with password hashing.
- **Announcement CRUD**: Users can Create, Read, Update, and Delete their own announcements.
- **Admin Panel**: Admins can manage all users and all announcements across the system.
- **Image Uploads (Bonus)**: 
  - Users can upload a profile picture.
  - Users can add an image to their announcements.
- **Responsive Design**: Simple and clean CSS styling.

## How to Run the Project
1. **Database Setup**:
   - Open your MySQL management tool (like phpMyAdmin).
   - Create a new database named `school_announcement_system`.
   - Import the `schema.sql` file provided in the project root.
2. **Project Deployment**:
   - Copy the project folder to your local server directory (e.g., `C:\laragon\www\` or `C:\xampp\htdocs\`).
3. **Configuration**:
   - Open `config/db.php` and verify the database credentials (host, username, password).
4. **Accessing the App**:
   - Open your browser and go to `http://localhost/schoolproject/` (or the folder name you chose).
5. **Default Admin Account**:
   - **Email**: `admin@example.com`
   - **Password**: `admin123`

## Project Structure
- `index.php`: Main page showing latest announcements.
- `register.php` / `login.php` / `logout.php`: Auth system.
- `profile.php`: User profile and image management.
- `add_announcement.php` / `edit_announcement.php` / `delete_announcement.php`: Announcement operations.
- `admin_users.php` / `admin_announcements.php`: Admin management pages.
- `config/db.php`: Database connection.
- `includes/`: Common header and footer.
- `assets/`: CSS and default images.
- `uploads/`: Directory for user-uploaded images.

## Clean Code & Comments
The code is written with simplicity in mind for students, following native PHP best practices and including helpful comments throughout.
