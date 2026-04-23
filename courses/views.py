from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Lesson, Enrollment, LessonProgress

def course_list(request):
    """List all available courses"""
    courses = Course.objects.filter(is_active=True)
    context = {
        'courses': courses,
    }
    return render(request, 'courses/list.html', context)

def course_detail(request, pk):
    """Show course details and lessons"""
    course = get_object_or_404(Course, pk=pk, is_active=True)
    lessons = course.lessons.all()
    
    # Check if user is enrolled
    is_enrolled = False
    if request.user.is_authenticated:
        is_enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
    
    context = {
        'course': course,
        'lessons': lessons,
        'is_enrolled': is_enrolled,
    }
    return render(request, 'courses/detail.html', context)

@login_required
def enroll_course(request, pk):
    """Enroll user in a course"""
    course = get_object_or_404(Course, pk=pk, is_active=True)
    
    # Check if already enrolled
    if Enrollment.objects.filter(user=request.user, course=course).exists():
        messages.warning(request, 'You are already enrolled in this course.')
        return redirect('courses:detail', pk=course.pk)
    
    # Create enrollment
    enrollment = Enrollment.objects.create(user=request.user, course=course)
    
    # Create lesson progress records
    for lesson in course.lessons.all():
        LessonProgress.objects.create(enrollment=enrollment, lesson=lesson)
    
    messages.success(request, f'Successfully enrolled in {course.title}!')
    return redirect('dashboard:course_detail', pk=course.pk)
