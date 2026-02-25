from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from .models import Task


class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'date_created', 'due_date', 'status', 'user')
    list_filter = ('status', 'date_created')
    search_fields = ('title', 'description', 'user__username')
    readonly_fields = ('date_created',)

    fieldsets = [
        ('', {'fields': ('title', 'description')}),
        ('Availability', {'fields': ('status', 'due_date', 'user')}),
    ]

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('photo',)}),
    )

# Register your models here.
admin.site.register(Task, TaskAdmin)
admin.site.register(CustomUser, CustomUserAdmin)
