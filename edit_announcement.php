<?php
require_once 'config/db.php';
include 'includes/header.php';

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$ann_id = $_GET['id'] ?? null;
if (!$ann_id) {
    header("Location: my_announcements.php");
    exit;
}

// Fetch announcement
$stmt = $pdo->prepare("SELECT * FROM announcements WHERE id = ?");
$stmt->execute([$ann_id]);
$ann = $stmt->fetch();

if (!$ann) {
    die("Announcement not found.");
}

// Check permissions: Owner or Admin
if ($ann['user_id'] != $_SESSION['user_id'] && $_SESSION['role'] !== 'admin') {
    die("Access denied.");
}

$error = '';
$success = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $title = $_POST['title'];
    $content = $_POST['content'];
    $image_name = $ann['image'];

    // Handle image upload
    if (isset($_FILES['image']) && $_FILES['image']['error'] === 0) {
        $allowed = ['jpg', 'jpeg', 'png', 'gif'];
        $filename = $_FILES['image']['name'];
        $ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));
        
        if (in_array($ext, $allowed)) {
            $new_image_name = uniqid('ann_', true) . "." . $ext;
            $upload_path = 'uploads/announcements/' . $new_image_name;
            if (move_uploaded_file($_FILES['image']['tmp_name'], $upload_path)) {
                // Delete old image
                if ($image_name && file_exists('uploads/announcements/' . $image_name)) {
                    unlink('uploads/announcements/' . $image_name);
                }
                $image_name = $new_image_name;
            } else {
                $error = "Failed to upload image.";
            }
        } else {
            $error = "Invalid file type.";
        }
    }

    if (empty($title) || empty($content)) {
        $error = 'Title and content are required.';
    }

    if (empty($error)) {
        $stmt = $pdo->prepare("UPDATE announcements SET title = ?, content = ?, image = ? WHERE id = ?");
        $stmt->execute([$title, $content, $image_name, $ann_id]);
        $success = 'Announcement updated successfully! <a href="my_announcements.php">Back to list</a>';
        
        // Refresh data
        $stmt = $pdo->prepare("SELECT * FROM announcements WHERE id = ?");
        $stmt->execute([$ann_id]);
        $ann = $stmt->fetch();
    }
}
?>

<h2>Edit Announcement</h2>

<?php if ($error): ?>
    <div class="alert alert-error"><?php echo $error; ?></div>
<?php endif; ?>

<?php if ($success): ?>
    <div class="alert alert-success"><?php echo $success; ?></div>
<?php endif; ?>

<form action="edit_announcement.php?id=<?php echo $ann_id; ?>" method="POST" enctype="multipart/form-data">
    <div class="form-group">
        <label>Announcement Title</label>
        <input type="text" name="title" value="<?php echo htmlspecialchars($ann['title']); ?>" required>
    </div>
    <div class="form-group">
        <label>Announcement Text</label>
        <textarea name="content" rows="5" required><?php echo htmlspecialchars($ann['content']); ?></textarea>
    </div>
    <div class="form-group">
        <label>Current Image</label>
        <?php if ($ann['image']): ?>
            <img src="uploads/announcements/<?php echo htmlspecialchars($ann['image']); ?>" alt="Current Image" style="max-width: 200px; display: block; margin-bottom: 10px;">
        <?php else: ?>
            <p>No image uploaded.</p>
        <?php endif; ?>
        <label>Change Image (Optional)</label>
        <input type="file" name="image">
    </div>
    <button type="submit" class="btn">Update Announcement</button>
</form>

<?php include 'includes/footer.php'; ?>
