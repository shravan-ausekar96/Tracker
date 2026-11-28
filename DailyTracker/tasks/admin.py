from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'progress_status', 'updated_at', 'created_at')
    list_filter = ('progress_status',)
    search_fields = ('title', 'description')