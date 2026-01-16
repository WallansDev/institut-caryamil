from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile, Class, Student, Photo, Discussion, Channel, Message, MessageImage


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'created_at')
    list_filter = ('role', 'created_at')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'user__email')


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('name', 'grade', 'teacher', 'created_at')
    list_filter = ('grade', 'created_at')
    search_fields = ('name', 'grade', 'teacher__username')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'class_student', 'date_of_birth', 'created_at')
    list_filter = ('class_student', 'created_at')
    search_fields = ('first_name', 'last_name')
    filter_horizontal = ('parents',)


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_by', 'class_photo', 'created_at')
    list_filter = ('created_at', 'class_photo')
    search_fields = ('title', 'description')
    filter_horizontal = ('students',)
    readonly_fields = ('created_at',)


@admin.register(Discussion)
class DiscussionAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'student', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('title', 'created_by__username', 'student__first_name', 'student__last_name')
    filter_horizontal = ('participants',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Channel)
class ChannelAdmin(admin.ModelAdmin):
    list_display = ('name', 'class_channel', 'created_by', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'class_channel__name')
    readonly_fields = ('created_at',)

class MessageImageInline(admin.TabularInline):
    model = MessageImage
    extra = 1

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('author', 'discussion', 'channel', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('content', 'author__username')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [MessageImageInline]

admin.site.register(MessageImage)