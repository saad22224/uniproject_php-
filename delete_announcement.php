<?php
require_once 'config/db.php';
session_start();

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$ann_id = $_GET['id'] ?? null;
if (!$ann_id) {
    header("Location: my_announcements.php");
}

// Fetch announcement to check ownership
$stmt = $pdo->prepare("SELECT * FROM announcements WHERE id = ?");
$stmt->execute([$ann_id]);
$ann = $stmt->fetch();

if (!$ann) {
    die("Announcement not found.");
}

// Check permissions
if ($ann['user_id'] != $_SESSION['user_id'] && $_SESSION['role'] !== 'admin') {
    die("Access denied.");
}

// Delete image if exists
if ($ann['image'] && file_exists('uploads/announcements/' . $ann['image'])) {
    unlink('uploads/announcements/' . $ann['image']);
}

// Delete record
$stmt = $pdo->prepare("DELETE FROM announcements WHERE id = ?");
$stmt->execute([$ann_id]);

$redirect = ($_SESSION['role'] === 'admin' && strpos($_SERVER['HTTP_REFERER'], 'admin_announcements.php') !== false) 
            ? 'admin_announcements.php' 
            : 'my_announcements.php';

header("Location: " . $redirect);
exit;
?>
