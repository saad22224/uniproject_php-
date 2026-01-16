<?php
require_once 'config/db.php';
include 'includes/header.php';

// Check if user is logged in
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$user_id = $_SESSION['user_id'];
$error = '';
$success = '';

// Fetch current user data
$stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
$stmt->execute([$user_id]);
$user = $stmt->fetch();

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $first_name = $_POST['first_name'];
    $last_name = $_POST['last_name'];
    $email = $_POST['email'];
    $password = $_POST['password'];

    // Handle profile image upload
    $profile_image = $user['profile_image'];
    if (isset($_FILES['profile_image']) && $_FILES['profile_image']['error'] === 0) {
        $allowed = ['jpg', 'jpeg', 'png', 'gif'];
        $filename = $_FILES['profile_image']['name'];
        $ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));
        
        if (in_array($ext, $allowed)) {
            $new_filename = uniqid('profile_', true) . "." . $ext;
            $upload_path = 'uploads/profiles/' . $new_filename;
            
            if (move_uploaded_file($_FILES['profile_image']['tmp_name'], $upload_path)) {
                // Delete old image if not default
                if ($user['profile_image'] !== 'default_profile.png' && file_exists('uploads/profiles/' . $user['profile_image'])) {
                    unlink('uploads/profiles/' . $user['profile_image']);
                }
                $profile_image = $new_filename;
            } else {
                $error = "Failed to upload image.";
            }
        } else {
            $error = "Invalid file type. Only JPG, PNG, GIF are allowed.";
        }
    }

    if (empty($error)) {
        if (!empty($password)) {
            // Update with password
            $hashed_password = password_hash($password, PASSWORD_DEFAULT);
            $stmt = $pdo->prepare("UPDATE users SET first_name = ?, last_name = ?, email = ?, password = ?, profile_image = ? WHERE id = ?");
            $stmt->execute([$first_name, $last_name, $email, $hashed_password, $profile_image, $user_id]);
        } else {
            // Update without password
            $stmt = $pdo->prepare("UPDATE users SET first_name = ?, last_name = ?, email = ?, profile_image = ? WHERE id = ?");
            $stmt->execute([$first_name, $last_name, $email, $profile_image, $user_id]);
        }
        
        // Update session
        $_SESSION['first_name'] = $first_name;
        
        $success = "Profile updated successfully!";
        // Refresh user data
        $stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
        $stmt->execute([$user_id]);
        $user = $stmt->fetch();
    }
}
?>

<h2>Edit Profile</h2>

<?php if ($error): ?>
    <div class="alert alert-error"><?php echo $error; ?></div>
<?php endif; ?>

<?php if ($success): ?>
    <div class="alert alert-success"><?php echo $success; ?></div>
<?php endif; ?>

<div style="text-align: center; margin-bottom: 20px;">
    <?php 
    $img_path = ($user['profile_image'] === 'default_profile.png') ? 'assets/default_profile.png' : 'uploads/profiles/' . $user['profile_image'];
    ?>
    <img src="<?php echo htmlspecialchars($img_path); ?>" alt="Profile Picture" class="profile-img">
</div>

<form action="profile.php" method="POST" enctype="multipart/form-data">
    <div class="form-group">
        <label>First Name</label>
        <input type="text" name="first_name" value="<?php echo htmlspecialchars($user['first_name']); ?>" required>
    </div>
    <div class="form-group">
        <label>Last Name</label>
        <input type="text" name="last_name" value="<?php echo htmlspecialchars($user['last_name']); ?>" required>
    </div>
    <div class="form-group">
        <label>Email</label>
        <input type="email" name="email" value="<?php echo htmlspecialchars($user['email']); ?>" required>
    </div>
    <div class="form-group">
        <label>New Password</label>
        <input type="password" name="password">
    </div>
    <div class="form-group">
        <label>Profile Image</label>
        <input type="file" name="profile_image">
    </div>
    <button type="submit" class="btn">Update Profile</button>
</form>

<?php include 'includes/footer.php'; ?>
