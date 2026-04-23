from django.shortcuts import render
from courses.models import Course

def home(request):
    """Homepage with hero section and featured courses"""
    featured_courses = Course.objects.filter(is_active=True)[:6]
    context = {
        'featured_courses': featured_courses,
    }
    return render(request, 'core/home.html', context)

def about(request):
    """About page with mission and vision"""
    return render(request, 'core/about.html')

def contact(request):
    """Contact page with contact form"""
    return render(request, 'core/contact.html')

def gallery(request):
    """Gallery page showcasing student projects"""
    return render(request, 'core/gallery.html')
