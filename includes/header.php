<?php
session_start();
header("Cache-Control: no-store, no-cache, must-revalidate, max-age=0");
header("Pragma: no-cache");
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Announcement Board</title>
    <link rel="stylesheet" href="assets/style.css">
</head>
<body>
    <header>
        <h1>School Announcement Board</h1>
    </header>
    <nav>
        <a href="index.php">Home</a>
        <?php if (isset($_SESSION['user_id'])): ?>
            <a href="my_announcements.php">My Announcements</a>
            <a href="profile.php">Profile</a>
            <?php if ($_SESSION['role'] === 'admin'): ?>
                <a href="admin_users.php">Manage Users</a>
                <a href="admin_announcements.php">All Announcements</a>
            <?php endif; ?>
            <a href="logout.php">Logout (<?php echo htmlspecialchars($_SESSION['first_name']); ?>)</a>
        <?php else: ?>
            <a href="login.php">Login</a>
            <a href="register.php">Register</a>
        <?php endif; ?>
    </nav>
    <container>
