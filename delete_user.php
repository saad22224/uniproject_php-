<?php
require_once 'config/db.php';
session_start();

if (!isset($_SESSION['role']) || $_SESSION['role'] !== 'admin') {
    die("Access denied.");
}

$user_id = $_GET['id'] ?? null;
if (!$user_id) {
    header("Location: admin_users.php");
    exit;
}

// Don't allow deleting self
if ($user_id == $_SESSION['user_id']) {
    die("You cannot delete yourself.");
}

// Fetch user to delete profile image
$stmt = $pdo->prepare("SELECT profile_image FROM users WHERE id = ?");
$stmt->execute([$user_id]);
$user = $stmt->fetch();

if ($user && $user['profile_image'] !== 'default_profile.png' && file_exists('uploads/profiles/' . $user['profile_image'])) {
    unlink('uploads/profiles/' . $user['profile_image']);
}

// Delete announcements images first
$stmt = $pdo->prepare("SELECT image FROM announcements WHERE user_id = ?");
$stmt->execute([$user_id]);
$anns = $stmt->fetchAll();
foreach ($anns as $ann) {
    if ($ann['image'] && file_exists('uploads/announcements/' . $ann['image'])) {
        unlink('uploads/announcements/' . $ann['image']);
    }
}

// Delete user (cascade will handle announcements if DB is set up right, but we delete images manually above)
$stmt = $pdo->prepare("DELETE FROM users WHERE id = ?");
$stmt->execute([$user_id]);

header("Location: admin_users.php");
exit;
?>
