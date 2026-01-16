<?php
require_once 'config/db.php';
include 'includes/header.php';

if (!isset($_SESSION['role']) || $_SESSION['role'] !== 'admin') {
    die("Access denied.");
}

// Fetch all announcements
$stmt = $pdo->query("
    SELECT a.*, u.first_name, u.last_name 
    FROM announcements a 
    JOIN users u ON a.user_id = u.id 
    ORDER BY a.created_at DESC
");
$announcements = $stmt->fetchAll();
?>

<h2>Admin: Manage All Announcements</h2>

<?php if (empty($announcements)): ?>
    <p>No announcements found.</p>
<?php else: ?>
    <table>
        <thead>
            <tr>
                <th>Title</th>
                <th>Author</th>
                <th>Date</th>
                <th>Actions</th>
            </tr>
        </thead>
        <tbody>
            <?php foreach ($announcements as $a): ?>
                <tr>
                    <td><?php echo htmlspecialchars($a['title']); ?></td>
                    <td><?php echo htmlspecialchars($a['first_name'] . ' ' . $a['last_name']); ?></td>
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
