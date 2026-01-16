<?php
require_once 'config/db.php';
include 'includes/header.php';

// Check if user is logged in
if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit;
}

$user_id = $_SESSION['user_id'];

// Fetch user's announcements
$stmt = $pdo->prepare("SELECT * FROM announcements WHERE user_id = ? ORDER BY created_at DESC");
$stmt->execute([$user_id]);
$announcements = $stmt->fetchAll();
?>

<div style="display: flex; justify-content: space-between; align-items: center;">
    <h2>My Announcements</h2>
    <a href="add_announcement.php" class="btn">Add New</a>
</div>

<?php if (empty($announcements)): ?>
    <p>You haven't posted any announcements yet.</p>
<?php else: ?>
    <table>
        <thead>
            <tr>
                <th>Title</th>
                <th>Date</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            <?php foreach ($announcements as $a): ?>
                <tr>
                    <td><?php echo htmlspecialchars($a['title']); ?></td>
                    <td><?php echo $a['created_at']; ?></td>
                    <td>
                        <a href="edit_announcement.php?id=<?php echo $a['id']; ?>" class="btn">Edit</a>
                        <a href="delete_announcement.php?id=<?php echo $a['id']; ?>" class="btn btn-danger" onclick="return confirm('Are you sure?')">Delete</a>
                    </td>
                </tr>
            <?php endforeach; ?>
        </tbody>
    </table>
<?php endif; ?>

<?php include 'includes/footer.php'; ?>
