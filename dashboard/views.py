from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from courses.models import Course, Enrollment, LessonProgress

@login_required
def dashboard_home(request):
    """Student dashboard homepage"""
    enrollments = Enrollment.objects.filter(user=request.user, is_active=True)
    
    # Calculate average progress
    if enrollments:
        total_progress = sum(enrollment.progress_percentage for enrollment in enrollments)
        average_progress = total_progress // len(enrollments)
    else:
        average_progress = 0
    
    # Count completed courses
    completed_courses = enrollments.filter(completed_at__isnull=False).count()
    
    context = {
        'enrollments': enrollments,
        'average_progress': average_progress,
        'completed_courses': completed_courses,
    }
    return render(request, 'dashboard/home.html', context)

@login_required
def my_courses(request):
    """List of enrolled courses"""
    enrollments = Enrollment.objects.filter(user=request.user, is_active=True)
    context = {
        'enrollments': enrollments,
    }
    return render(request, 'dashboard/my_courses.html', context)

@login_required
def course_detail(request, pk):
    """Course detail for enrolled students"""
    enrollment = get_object_or_404(Enrollment, user=request.user, course__pk=pk, is_active=True)
    lessons = enrollment.course.lessons.all()
    
    # Get progress for each lesson
    lesson_progress = {}
    for lesson in lessons:
        progress = LessonProgress.objects.filter(enrollment=enrollment, lesson=lesson).first()
        lesson_progress[lesson.id] = progress.completed if progress else False
    
    context = {
        'enrollment': enrollment,
        'lessons': lessons,
        'lesson_progress': lesson_progress,
    }
    return render(request, 'dashboard/course_detail.html', context)

@login_required
def lesson_detail(request, pk):
    """Lesson detail view for enrolled students"""
    lesson = get_object_or_404(Lesson, pk=pk)
    enrollment = get_object_or_404(Enrollment, user=request.user, course=lesson.course, is_active=True)
    progress = get_object_or_404(LessonProgress, enrollment=enrollment, lesson=lesson)
    
    context = {
        'lesson': lesson,
        'enrollment': enrollment,
        'progress': progress,
    }
    return render(request, 'dashboard/lesson_detail.html', context)
