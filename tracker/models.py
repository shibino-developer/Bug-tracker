from django.db import models
from django.contrib.auth.models import AbstractUser


# =========================================================
# CUSTOM USER MODEL
# =========================================================

class User(AbstractUser):

    ROLE_CHOICES = (
        ('REPORTER', 'Reporter'),
        ('DEVELOPER', 'Developer'),
        ('QA_LEAD', 'QA Lead'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='REPORTER'
    )

    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to='profile_images/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['username']

    def __str__(self):
        return f"{self.username} - {self.role}"


# =========================================================
# PROJECT MODEL
# =========================================================

class Project(models.Model):

    STATUS_CHOICES = (
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('ON_HOLD', 'On Hold'),
    )

    name = models.CharField(
        max_length=255
    )

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='projects_created'
    )

    team_members = models.ManyToManyField(
        User,
        related_name='assigned_projects',
        blank=True
    )

    start_date = models.DateField(
        blank=True,
        null=True
    )

    end_date = models.DateField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


# =========================================================
# BUG MODEL
# =========================================================

class Bug(models.Model):

    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
        ('CLOSED', 'Closed'),
        ('REOPENED', 'Reopened'),
    )

    PRIORITY_CHOICES = (
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('CRITICAL', 'Critical'),
    )

    SEVERITY_CHOICES = (
        ('MINOR', 'Minor'),
        ('MAJOR', 'Major'),
        ('CRITICAL', 'Critical'),
    )

    BUG_TYPE_CHOICES = (
        ('UI', 'UI Bug'),
        ('FUNCTIONAL', 'Functional Bug'),
        ('PERFORMANCE', 'Performance Bug'),
        ('SECURITY', 'Security Bug'),
        ('DATABASE', 'Database Bug'),
        ('API', 'API Bug'),
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='bugs'
    )

    reported_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reported_bugs'
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_bugs'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='MEDIUM'
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default='MAJOR'
    )

    bug_type = models.CharField(
        max_length=20,
        choices=BUG_TYPE_CHOICES,
        default='FUNCTIONAL'
    )

    steps_to_reproduce = models.TextField(
        blank=True,
        null=True
    )

    expected_result = models.TextField(
        blank=True,
        null=True
    )

    actual_result = models.TextField(
        blank=True,
        null=True
    )

    attachment = models.FileField(
        upload_to='bug_attachments/',
        blank=True,
        null=True
    )

    due_date = models.DateField(
        blank=True,
        null=True
    )

    resolved_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# =========================================================
# TEST CASE MODEL
# =========================================================

class TestCase(models.Model):

    STATUS_CHOICES = (
        ('PASSED', 'Passed'),
        ('FAILED', 'Failed'),
        ('BLOCKED', 'Blocked'),
        ('NOT_RUN', 'Not Run'),
    )

    PRIORITY_CHOICES = (
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='test_cases'
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    preconditions = models.TextField(
        blank=True,
        null=True
    )

    test_steps = models.TextField()

    expected_result = models.TextField()

    actual_result = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='NOT_RUN'
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='MEDIUM'
    )

    executed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='executed_test_cases'
    )

    execution_date = models.DateTimeField(
        blank=True,
        null=True
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_test_cases'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


# =========================================================
# COMMENT MODEL
# =========================================================

class Comment(models.Model):

    bug = models.ForeignKey(
        Bug,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.user.username} commented on {self.bug.title}"


# =========================================================
# BUG HISTORY MODEL
# =========================================================

class BugHistory(models.Model):

    bug = models.ForeignKey(
        Bug,
        on_delete=models.CASCADE,
        related_name='history'
    )

    changed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    old_status = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    new_status = models.CharField(
        max_length=20
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    changed_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['-changed_at']
        verbose_name_plural = 'Bug Histories'

    def __str__(self):
        return f"{self.bug.title} - {self.new_status}"