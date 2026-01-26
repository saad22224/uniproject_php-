from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_font("Arial", 'B', 16)

pdf.cell(0, 10, "Simple Announcement Board System - Project Report", ln=True, align='C')
pdf.ln(5)

pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Overview", ln=True)
pdf.set_font("Arial", '', 12)
pdf.multi_cell(0, 7, "This is a simple web application built using native PHP and MySQL. It allows users to register, log in, and manage announcements. The system supports two roles: User and Admin.")
pdf.ln(3)

pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Features Implemented", ln=True)
pdf.set_font("Arial", '', 12)
features = [
    "Registration & Login: Secure user authentication with password hashing.",
    "Announcement CRUD: Users can Create, Read, Update, and Delete their own announcements.",
    "Admin Panel: Admins can manage all users and all announcements across the system.",
    "Image Uploads (Bonus): Users can upload a profile picture, add image to announcements.",
    "Responsive Design: Simple and clean CSS styling."
]
for f in features:
    pdf.multi_cell(0, 7, "- " + f)
pdf.ln(3)

pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "How to Run the Project", ln=True)
pdf.set_font("Arial", '', 12)
how_to_run = (
    "1. Database Setup: Create DB 'school_announcement_system' and import schema.sql\n"
    "2. Project Deployment: Copy folder to server directory\n"
    "3. Configuration: Check db credentials in config/db.php\n"
    "4. Accessing the App: Go to http://localhost/schoolproject/\n"
    "5. Default Admin Account: Email: admin@gmail.com, Password: 12345678"
)
pdf.multi_cell(0, 7, how_to_run)
pdf.ln(3)

pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Project Structure", ln=True)
pdf.set_font("Arial", '', 12)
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
    pdf.multi_cell(0, 7, "- " + s)
pdf.ln(3)

pdf.set_font("Arial", 'B', 14)
pdf.cell(0, 10, "Clean Code & Comments", ln=True)
pdf.set_font("Arial", '', 12)
pdf.multi_cell(0, 7, "The code is written with simplicity in mind, following native PHP best practices with helpful comments.")

pdf.output("Simple_Announcement_Board_System_Report.pdf")
print("PDF Created Successfully!")
