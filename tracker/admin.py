from django.contrib import admin
from .models import User, Project, Bug, TestCase, Comment


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_by', 'created_at')


@admin.register(Bug)
class BugAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'project',
        'status',
        'priority',
        'assigned_to',
    )


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'status', 'created_by')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('bug', 'user', 'created_at')