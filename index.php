<?php
require_once 'config/db.php';
include 'includes/header.php';

// Fetch latest announcements with user info
$stmt = $pdo->query("
    SELECT a.*, u.first_name, u.last_name 
    FROM announcements a 
    JOIN users u ON a.user_id = u.id 
    ORDER BY a.created_at DESC 
    LIMIT 10
");

$announcements = $stmt->fetchAll();
?>

<h2>Latest Announcements</h2>

<?php if (empty($announcements)): ?>
    <p>No announcements yet.</p>
<?php else: ?>
    <?php foreach ($announcements as $a): ?>
        <div class="announcement">
            <h3><?php echo htmlspecialchars($a['title']); ?></h3>
            <p class="meta">Posted by <?php echo htmlspecialchars($a['first_name'] . ' ' . $a['last_name']); ?> on <?php echo $a['created_at']; ?></p>
            <?php if ($a['image']): ?>
                <img src="uploads/announcements/<?php echo htmlspecialchars($a['image']); ?>" alt="Announcement Image">
            <?php endif; ?>
            <p><?php echo nl2br(htmlspecialchars($a['content'])); ?></p>
        </div>
    <?php endforeach; ?>
<?php endif; ?>

<?php include 'includes/footer.php'; ?>
