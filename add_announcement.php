<?php
require_once 'config/db.php';
include 'includes/header.php';

// Check if user is logged in
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$error = '';
$success = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $title = $_POST['title'];
    $content = $_POST['content'];
    $user_id = $_SESSION['user_id'];
    $image_name = null;

    // Handle image upload
    if (isset($_FILES['image']) && $_FILES['image']['error'] === 0) {
        $allowed = ['jpg', 'jpeg', 'png', 'gif'];
        $filename = $_FILES['image']['name'];
        $ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));
        
        if (in_array($ext, $allowed)) {
            $image_name = uniqid('ann_', true) . "." . $ext;
            $upload_path = 'uploads/announcements/' . $image_name;
            if (!move_uploaded_file($_FILES['image']['tmp_name'], $upload_path)) {
                $error = "Failed to upload image.";
                $image_name = null;
            }
        } else {
            $error = "Invalid file type. Only JPG, PNG, GIF are allowed.";
        }
    }

    if (empty($title) || empty($content)) {
        $error = 'Title and content are required.';
    }

    if (empty($error)) {
        $stmt = $pdo->prepare("INSERT INTO announcements (user_id, title, content, image) VALUES (?, ?, ?, ?)");
        $stmt->execute([$user_id, $title, $content, $image_name]);
        $success = 'Announcement added successfully! <a href="index.php">View Home</a>';
    }
}
?>

<h2>Add New Announcement</h2>

<?php if ($error): ?>
    <div class="alert alert-error"><?php echo $error; ?></div>
<?php endif; ?>

<?php if ($success): ?>
    <div class="alert alert-success"><?php echo $success; ?></div>
<?php endif; ?>

<form action="add_announcement.php" method="POST" enctype="multipart/form-data">
    <div class="form-group">
        <label>Announcement Title</label>
        <input type="text" name="title" required>
    </div>
    <div class="form-group">
        <label>Announcement Text</label>
        <textarea name="content" rows="5" required></textarea>
    </div>
    <div class="form-group">
        <label>Upload Image (Optional)</label>
        <input type="file" name="image">
    </div>
    <button type="submit" class="btn">Post Announcement</button>
</form>

<?php include 'includes/footer.php'; ?>
