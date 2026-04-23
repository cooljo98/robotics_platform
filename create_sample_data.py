import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'robotics_platform.settings')
django.setup()

from courses.models import Course, Lesson

def create_sample_courses():
    """Create sample courses with lessons"""
    
    # Course 1: Introduction to Robotics
    course1 = Course.objects.create(
        title="Introduction to Robotics",
        description="Learn the fundamentals of robotics including electronics, programming, and mechanical design. Perfect for beginners who want to start their robotics journey.",
        level="beginner",
        instructor="Dr. Sarah Johnson",
        price=0.00,  # Free course
        is_active=True
    )
    
    # Lessons for Course 1
    Lesson.objects.create(
        course=course1,
        title="What is Robotics?",
        content="Robotics is an interdisciplinary field that combines engineering, computer science, and technology to design, build, and operate robots. In this lesson, you'll learn about the history of robotics and how robots are used in various industries today.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=1,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course1,
        title="Basic Electronics",
        content="Understanding basic electronics is crucial for robotics. This lesson covers fundamental concepts like voltage, current, resistance, and how to use breadboards and basic components.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=2,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course1,
        title="Introduction to Arduino",
        content="Arduino is a popular microcontroller platform for robotics projects. Learn how to set up your Arduino board, write basic programs, and control LEDs and motors.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=3,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course1,
        title="Building Your First Robot",
        content="Put everything together to build your first simple robot. This hands-on project will teach you about mechanical assembly, wiring, and programming.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=4,
        is_free=False
    )
    
    # Course 2: Arduino Basics
    course2 = Course.objects.create(
        title="Arduino Basics",
        description="Master Arduino programming and electronics. Learn to build interactive projects with sensors, motors, and displays.",
        level="beginner",
        instructor="Mike Chen",
        price=49.99,
        is_active=True
    )
    
    # Lessons for Course 2
    Lesson.objects.create(
        course=course2,
        title="Getting Started with Arduino",
        content="Learn how to install the Arduino IDE, set up your board, and write your first program to blink an LED.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=1,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course2,
        title="Digital Input and Output",
        content="Understand how to read digital signals from buttons and switches, and control digital outputs like LEDs and buzzers.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=2,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course2,
        title="Analog Sensors",
        content="Learn to work with analog sensors like light sensors, temperature sensors, and potentiometers.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=3,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course2,
        title="Motor Control",
        content="Control DC motors and servo motors with Arduino. Build projects that can move and interact with the physical world.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=4,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course2,
        title="LCD Display Projects",
        content="Add LCD displays to your projects to show information and create interactive user interfaces.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=5,
        is_free=False
    )
    
    # Course 3: Python for Robotics
    course3 = Course.objects.create(
        title="Python for Robotics",
        description="Learn Python programming for robotics applications. Control robots, process sensor data, and implement AI algorithms.",
        level="intermediate",
        instructor="Dr. Emily Rodriguez",
        price=79.99,
        is_active=True
    )
    
    # Lessons for Course 3
    Lesson.objects.create(
        course=course3,
        title="Python Basics for Robotics",
        content="Learn Python fundamentals specifically for robotics applications including data types, control structures, and functions.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=1,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course3,
        title="Working with Sensors",
        content="Use Python to read data from various sensors and process the information for decision making.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=2,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course3,
        title="Computer Vision Basics",
        content="Introduction to computer vision using Python and OpenCV for robot vision systems.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=3,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course3,
        title="Machine Learning for Robots",
        content="Learn basic machine learning concepts and how to apply them to robotics problems.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=4,
        is_free=False
    )
    
    # Course 4: Sensor Integration
    course4 = Course.objects.create(
        title="Sensor Integration",
        description="Master the art of integrating various sensors into robotics projects. From ultrasonic to IMU sensors.",
        level="intermediate",
        instructor="Alex Thompson",
        price=89.99,
        is_active=True
    )
    
    # Lessons for Course 4
    Lesson.objects.create(
        course=course4,
        title="Ultrasonic Sensors",
        content="Learn to use ultrasonic sensors for distance measurement and obstacle detection in robotics projects.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=1,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course4,
        title="Temperature and Humidity Sensors",
        content="Integrate environmental sensors to monitor temperature and humidity in your robotics projects.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=2,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course4,
        title="IMU and Motion Sensors",
        content="Work with Inertial Measurement Units (IMU) to detect orientation and motion in your robots.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=3,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course4,
        title="Camera and Vision Sensors",
        content="Integrate cameras and computer vision sensors to give your robots the ability to see and interpret their environment.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=4,
        is_free=False
    )
    
    # Course 5: Robot Arm Programming
    course5 = Course.objects.create(
        title="Robot Arm Programming",
        description="Learn to program and control robotic arms. Perfect for advanced students interested in industrial robotics.",
        level="advanced",
        instructor="Dr. James Wilson",
        price=129.99,
        is_active=True
    )
    
    # Lessons for Course 5
    Lesson.objects.create(
        course=course5,
        title="Introduction to Robot Arms",
        content="Learn about different types of robot arms, their applications, and basic kinematics concepts.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=1,
        is_free=True
    )
    
    Lesson.objects.create(
        course=course5,
        title="Forward and Inverse Kinematics",
        content="Master the mathematics behind robot arm movement and position control.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=2,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course5,
        title="Path Planning",
        content="Learn to plan smooth and efficient paths for robot arm movements.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=3,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course5,
        title="Gripper Control",
        content="Control grippers and end effectors for pick and place operations.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=4,
        is_free=False
    )
    
    Lesson.objects.create(
        course=course5,
        title="Advanced Robot Programming",
        content="Advanced programming techniques for complex robot arm operations and automation.",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        order=5,
        is_free=False
    )
    
    print(f"Created {Course.objects.count()} courses with {Lesson.objects.count()} lessons")
    print("Sample courses created successfully!")

if __name__ == "__main__":
    create_sample_courses()
