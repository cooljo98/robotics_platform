# Robotics Education Platform

A Django-based learning management system for robotics education, inspired by RoboKorda. This platform provides primary and secondary students with access to robotics courses, lessons, and progress tracking.

## Features

- **Course Management**: Complete course system with lessons and enrollment
- **User Authentication**: Registration, login, and profile management
- **Student Dashboard**: Track progress and access enrolled courses
- **Responsive Design**: Mobile-friendly Bootstrap 5 interface
- **Admin Panel**: Easy content management through Django admin
- **Progress Tracking**: Monitor lesson completion and course progress

## Quick Start

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd robotics_platform
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Load sample data**
   ```bash
   python create_sample_data.py
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

Visit http://127.0.0.1:8000 to see the application.

## Project Structure

```
robotics_platform/
├── core/               # Public pages (home, about, contact, gallery)
├── users/              # Authentication (login, register, profile)
├── courses/            # Core LMS system (courses, lessons, enrollments)
├── dashboard/          # Student area (my courses, progress)
├── templates/          # All HTML templates
├── static/             # CSS, JS, images
├── media/              # User uploads, course content
└── robotics_platform/  # Django project settings
```

## Models

### Course
- Title, description, level, instructor
- Price and availability settings
- Lesson relationships

### Lesson
- Course association, title, content
- Video URLs and ordering
- Free preview options

### Enrollment
- User-course relationships
- Progress tracking
- Completion status

### LessonProgress
- Per-lesson progress tracking
- Completion timestamps

## Deployment

### Render (Recommended)
1. Connect your GitHub repository to Render
2. Use the provided `render.yaml` configuration
3. Set environment variables in Render dashboard
4. Deploy automatically

### Manual Deployment
1. Set `DEBUG=False` in production
2. Configure database (PostgreSQL recommended)
3. Set `ALLOWED_HOSTS` appropriately
4. Collect static files: `python manage.py collectstatic`
5. Use a production WSGI server like Gunicorn

## Admin Access

Visit `/admin` to access the Django admin panel:
- Username: `admin`
- Password: (set during createsuperuser)

From the admin panel you can:
- Create and manage courses
- Add lessons to courses
- View user enrollments
- Monitor student progress

## Sample Data

The `create_sample_data.py` script creates:
- 5 sample courses (Beginner to Advanced)
- 22 lessons across all courses
- Realistic robotics content

Run it to populate your development environment with sample content.

## Technologies Used

- **Backend**: Django 6.0.4
- **Frontend**: Bootstrap 5, Font Awesome
- **Database**: SQLite (dev), PostgreSQL (prod)
- **Deployment**: Render, Gunicorn
- **Forms**: Django Crispy Forms with Bootstrap 5

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For questions or support, please open an issue in the repository.
