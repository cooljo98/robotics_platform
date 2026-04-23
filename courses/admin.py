from django.contrib import admin
from .models import Course, Lesson, Enrollment, LessonProgress

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'level', 'instructor', 'price', 'is_active', 'created_at']
    list_filter = ['level', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'instructor']
    prepopulated_fields = {}
    readonly_fields = ['created_at', 'updated_at']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'order', 'is_free', 'created_at']
    list_filter = ['course', 'is_free', 'created_at']
    search_fields = ['title', 'content']
    ordering = ['course', 'order']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'enrolled_at', 'completed_at', 'is_active']
    list_filter = ['is_active', 'enrolled_at', 'completed_at']
    search_fields = ['user__username', 'course__title']
    readonly_fields = ['enrolled_at']

@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ['enrollment', 'lesson', 'completed', 'completed_at']
    list_filter = ['completed', 'completed_at']
    search_fields = ['enrollment__user__username', 'lesson__title']
    readonly_fields = ['completed_at']
