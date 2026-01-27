from fpdf import FPDF
import subprocess
import os
import time

# Function to take screenshots using Selenium
def take_screenshot(url, filename, headless=True, login_email=None, login_password=None):
    """Take a screenshot of a website URL with optional login"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--start-maximized")
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.set_window_size(1400, 900)
        
        # If login credentials provided, login first
        if login_email and login_password:
            base_url = "http://localhost:8000"
            driver.get(f"{base_url}/login.php")
            time.sleep(2)
            
            try:
                # Find and fill email field
                email_field = driver.find_element(By.NAME, "email")
                email_field.clear()
                email_field.send_keys(login_email)
                time.sleep(1)
                
                # Find and fill password field
                password_field = driver.find_element(By.NAME, "password")
                password_field.clear()
                password_field.send_keys(login_password)
                time.sleep(1)
                
                # Find and click login button - try different selectors
                try:
                    # Try finding by name first
                    login_button = driver.find_element(By.NAME, "login")
                except:
                    # If not found, try finding by type=submit
                    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
                
                login_button.click()
                time.sleep(4)  # Wait for login to complete and redirect
            except Exception as login_error:
                print(f"Login error: {login_error}")
        
        # Now navigate to the desired URL
        driver.get(url)
        time.sleep(2)  # Wait for page to load
        
        # Take screenshot
        driver.save_screenshot(filename)
        driver.quit()
        return True
    except Exception as e:
        print(f"Error taking screenshot of {url}: {e}")
        return False

# Take screenshots of main pages
base_url = "http://localhost:8000"
screenshots = [
    (f"{base_url}/", "screenshot_home.png", "Home Page", None, None),
    (f"{base_url}/register.php", "screenshot_register.png", "Registration Page", None, None),
    (f"{base_url}/login.php", "screenshot_login.png", "Login Page", None, None),
    (f"{base_url}/add_announcement.php", "screenshot_add_announcement.png", "Add Announcement Page", "saad1@gmail.com", "12345678"),
    (f"{base_url}/admin_announcements.php", "screenshot_admin_announcements.png", "Admin Announcements Page", "admin@gmail.com", "100200300"),
]

print("Taking screenshots...")
screenshot_files = []
for url, filename, title, email, password in screenshots:
    if take_screenshot(url, filename, login_email=email, login_password=password):
        screenshot_files.append((filename, title))
        print(f"✓ Screenshot saved: {filename}")
    else:
        print(f"✗ Failed to capture: {filename}")

# Create PDF
pdf = FPDF(orientation='P', unit='mm', format='A4')
pdf.add_page()
pdf.set_margins(15, 15, 15)
pdf.set_auto_page_break(auto=True, margin=15)

# ===== Page 1: Title & Overview =====
pdf.set_font("Helvetica", 'B', 22)
pdf.cell(0, 15, "School Announcement Board System", align='C', new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 14)
pdf.cell(0, 10, "System Announcement Board", align='C', new_x='LMARGIN', new_y='NEXT')
pdf.ln(10)

# Project Summary
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Project Summary", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
summary = """This project is a simple web application for managing school announcements built using PHP and MySQL.

The system provides users with:
- Secure registration and login functionality
- Ability to create, edit, and delete their own announcements
- Upload personal photos and announcement images
- View all announcements on the home page

System administrators can:
- Manage all users in the system
- Manage all announcements
- Delete inappropriate announcements

The application is designed with simplicity and ease of use in mind with a clean and beautiful interface."""
pdf.multi_cell(180, 5, summary)
pdf.ln(10)

# Key Features
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Key Features", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
features_text = """- Secure registration and login with password encryption
- Complete announcement management (create, edit, delete, view)
- Admin dashboard to manage users and announcements
- Image upload capability for profiles and announcements
- Responsive and user-friendly interface"""
pdf.multi_cell(180, 5, features_text)

# ===== Page 2: Home Page =====
pdf.add_page()
pdf.set_font("Helvetica", 'B', 16)
pdf.cell(0, 12, "1. Home Page", new_x='LMARGIN', new_y='NEXT')
pdf.ln(5)

if os.path.exists("screenshot_home.png"):
    try:
        pdf.image("screenshot_home.png", x=15, w=180, h=100)
        pdf.ln(2)
    except:
        pass

pdf.set_font("Helvetica", 'B', 12)
pdf.cell(0, 8, "Description:", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
home_desc = """This is the main page of the application where all recent announcements are displayed.

Contents:
* Top Navigation Bar contains:
  - Application name
  - Links to profile, announcements, and logout (for logged-in users)
  - Registration and login buttons (for visitors)

* Main Announcements Section displays:
  - All published announcements sorted by latest date
  - For each announcement: author, date, description, and image if available
  - Edit and delete buttons (for the owner only)
  - Like/comment section (if implemented)"""
pdf.multi_cell(180, 5, home_desc)

# ===== Page 3: Registration Page =====
pdf.add_page()
pdf.set_font("Helvetica", 'B', 16)
pdf.cell(0, 12, "2. Registration Page", new_x='LMARGIN', new_y='NEXT')
pdf.ln(5)

if os.path.exists("screenshot_register.png"):
    try:
        pdf.image("screenshot_register.png", x=15, w=180, h=100)
        pdf.ln(2)
    except:
        pass

pdf.set_font("Helvetica", 'B', 12)
pdf.cell(0, 8, "Description:", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
register_desc = """The registration page allows new users to create a new account in the system.

Contents:
* Registration Form contains:
  - Email field (with duplicate checking)
  - Password field (with minimum character requirement)
  - Password confirmation field
  - Register button
  - Link to login if you already have an account

* Data Validation:
  - Ensures no fields are left empty
  - Verifies email format is correct
  - Verifies passwords match
  - Password is encrypted before saving to database
  - Prevents duplicate emails"""
pdf.multi_cell(180, 5, register_desc)

# ===== Page 4: Login Page =====
pdf.add_page()
pdf.set_font("Helvetica", 'B', 16)
pdf.cell(0, 12, "3. Login Page", new_x='LMARGIN', new_y='NEXT')
pdf.ln(5)

if os.path.exists("screenshot_login.png"):
    try:
        pdf.image("screenshot_login.png", x=15, w=180, h=100)
        pdf.ln(2)
    except:
        pass

pdf.set_font("Helvetica", 'B', 12)
pdf.cell(0, 8, "Description:", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
login_desc = """The login page allows registered users to log in to their accounts.

Contents:
* Login Form contains:
  - Email field
  - Password field
  - Login button
  - Link to registration if you don't have an account

* Security Features:
  - Verifies user exists in database
  - Verifies password using hash comparison
  - Creates a session for the user
  - Redirects to home page after successful login
  - Displays error messages for invalid credentials"""
pdf.multi_cell(180, 5, login_desc)

# ===== Page 5: Add Announcement =====
pdf.add_page()
pdf.set_font("Helvetica", 'B', 16)
pdf.cell(0, 12, "4. Add Announcement Page", new_x='LMARGIN', new_y='NEXT')
pdf.ln(5)

if os.path.exists("screenshot_add_announcement.png"):
    try:
        pdf.image("screenshot_add_announcement.png", x=15, w=180, h=100)
        pdf.ln(2)
    except:
        pass

pdf.set_font("Helvetica", 'B', 12)
pdf.cell(0, 8, "Description:", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
add_desc = """The add announcement page is available only to logged-in users.

Contents:
* Announcement Form contains:
  - Title field
  - Description/Content field
  - Image upload field (optional)
  - Publish button
  - Cancel button

* Features:
  - Announcement is automatically saved under the current user's name
  - Image is stored in the uploads folder
  - Publish date is recorded automatically
  - After publishing, redirects to home page to view the new announcement
  - Form validation ensures all required fields are filled
  - Image size and type validation"""
pdf.multi_cell(180, 5, add_desc)

# ===== Page 6: Admin Dashboard =====
pdf.add_page()
pdf.set_font("Helvetica", 'B', 16)
pdf.cell(0, 12, "5. Admin Dashboard - Announcements", new_x='LMARGIN', new_y='NEXT')
pdf.ln(5)

if os.path.exists("screenshot_admin_announcements.png"):
    try:
        pdf.image("screenshot_admin_announcements.png", x=15, w=180, h=100)
        pdf.ln(2)
    except:
        pass

pdf.set_font("Helvetica", 'B', 12)
pdf.cell(0, 8, "Description:", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 11)
admin_desc = """The admin dashboard is available only to administrators and allows management of all announcements and users.

Contents:
* Announcements Section displays:
  - Table with all announcements in the system
  - Announcement information: title, author, date, status
  - Edit and delete buttons for any announcement

* Users Section displays:
  - Table with all users
  - User information: email, registration date, role (Admin/User)
  - Delete buttons or role change options

* Admin Features:
  - Delete inappropriate announcements
  - Delete violating users
  - Monitor all platform activities
  - Search and filter by author or date
  - Manage user permissions
  - View detailed user information"""
pdf.multi_cell(180, 5, admin_desc)

# Save PDF
pdf_file = "Simple_Announcement_Board_System_Report.pdf"
pdf.output(pdf_file)
print(f"\n✓ PDF Created Successfully: {pdf_file}")
print(f"  Location: {os.path.abspath(pdf_file)}")
