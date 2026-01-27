from fpdf import FPDF
import subprocess
import os
import time

# Function to take screenshots using Selenium
def take_screenshot(url, filename, headless=True):
    """Take a screenshot of a website URL"""
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--start-maximized")
        
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        time.sleep(2)  # Wait for page to load
        
        # Get page dimensions and set window size
        driver.set_window_size(1400, 900)
        driver.save_screenshot(filename)
        driver.quit()
        return True
    except Exception as e:
        print(f"Error taking screenshot of {url}: {e}")
        return False

# Take screenshots of main pages
base_url = "http://localhost:8000"
screenshots = [
    (f"{base_url}/", "screenshot_home.png", "Home Page"),
    (f"{base_url}/register.php", "screenshot_register.png", "Registration Page"),
    (f"{base_url}/login.php", "screenshot_login.png", "Login Page"),
    (f"{base_url}/add_announcement.php", "screenshot_add_announcement.png", "Add Announcement Page"),
    (f"{base_url}/admin_announcements.php", "screenshot_admin_announcements.png", "Admin Announcements Page"),
]

print("Taking screenshots...")
screenshot_files = []
for url, filename, title in screenshots:
    if take_screenshot(url, filename):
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
pdf.set_font("Helvetica", 'B', 20)
pdf.cell(0, 15, "Simple Announcement Board System", align='C', new_x='LMARGIN', new_y='NEXT')
pdf.cell(0, 8, "Project Report", align='C', new_x='LMARGIN', new_y='NEXT')
pdf.ln(10)

# Overview
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Overview", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 12)
overview_text = "This is a simple web application built using native PHP and MySQL. It allows users to register, log in, and manage announcements. The system supports two roles: User and Admin."
pdf.multi_cell(180, 6, overview_text)
pdf.ln(5)

# Features
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Features Implemented", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 12)
features = [
    "Registration & Login: Secure user authentication with password hashing.",
    "Announcement CRUD: Users can Create, Read, Update, and Delete their own announcements.",
    "Admin Panel: Admins can manage all users and all announcements across the system.",
    "Image Uploads (Bonus): Users can upload a profile picture, add image to announcements.",
    "Responsive Design: Simple and clean CSS styling."
]
for f in features:
    pdf.multi_cell(180, 6, "- " + f)
pdf.ln(5)

# How to Run
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "How to Run the Project", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 12)
how_to_run = (
    "1. Database Setup: Create DB 'school_announcement_system' and import schema.sql\n"
    "2. Project Deployment: Copy folder to server directory\n"
    "3. Configuration: Check db credentials in config/db.php\n"
    "4. Accessing the App: Go to http://localhost:8000/\n"
    "5. Default Admin Account: Email: admin@gmail.com, Password: 12345678"
)
pdf.multi_cell(180, 6, how_to_run)
pdf.ln(5)

# Project Structure
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Project Structure", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 12)
structure = [
    "index.php: Main page showing latest announcements.",
    "register.php / login.php / logout.php: Auth system.",
    "profile.php: User profile and image management.",
    "add_announcement.php / edit_announcement.php / delete_announcement.php: Announcement operations.",
    "admin_users.php / admin_announcements.php: Admin management pages.",
    "config/db.php: Database connection.",
    "includes/: Common header and footer.",
    "assets/: CSS and default images.",
    "uploads/: Directory for user-uploaded images."
]
for s in structure:
    pdf.multi_cell(180, 6, "- " + s)
pdf.ln(5)

# Clean Code
pdf.set_font("Helvetica", 'B', 14)
pdf.cell(0, 10, "Clean Code & Comments", new_x='LMARGIN', new_y='NEXT')
pdf.set_font("Helvetica", '', 12)
pdf.multi_cell(180, 6, "The code is written with simplicity in mind, following native PHP best practices with helpful comments.")
pdf.ln(10)

# ===== Screenshots Pages =====
screenshot_mappings = [
    ("screenshot_home.png", "Home Page"),
    ("screenshot_register.png", "Registration Page"),
    ("screenshot_login.png", "Login Page"),
    ("screenshot_add_announcement.png", "Add Announcement Page"),
    ("screenshot_admin_announcements.png", "Admin Announcements Page"),
]

for screenshot_file, title in screenshot_mappings:
    if os.path.exists(screenshot_file):
        pdf.add_page()
        pdf.set_font("Helvetica", 'B', 16)
        pdf.cell(0, 10, title, new_x='LMARGIN', new_y='NEXT')
        pdf.ln(5)
        
        try:
            pdf.image(screenshot_file, x=15, w=180)
        except Exception as e:
            pdf.set_font("Helvetica", '', 12)
            pdf.multi_cell(180, 6, f"Error inserting image: {title}")

# Save PDF
pdf_file = "Simple_Announcement_Board_System_Report.pdf"
pdf.output(pdf_file)
print(f"\n✓ PDF Created Successfully: {pdf_file}")
print(f"  Location: {os.path.abspath(pdf_file)}")
