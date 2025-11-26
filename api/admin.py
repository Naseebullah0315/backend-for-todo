from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(TodoModel)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'is_completed', 'created_at', 'updated_at', 'due_date', 'reminder']
