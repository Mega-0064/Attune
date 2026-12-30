from django.contrib import admin
from .models import Task, Subtask

# Register your models here.
class SubtaskInline(admin.TabularInline):
    model = Subtask
    extra = 1

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "user",
        "priority",
        "status",
        "due_date",
        "created_at",
    )

    list_filter = (
        "priority",
        "status",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
        "user_username"
    )

    inlines = [SubtaskInline]

@admin.register(Subtask)
class SubtaskAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "task",
        "is_completed",
        "order"
    )

    list_filter = ("is_completed",)
    search_fields = ("title",)