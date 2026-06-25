
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Course
from django.shortcuts import render, redirect, get_object_or_404
from .models import Faculty
from .models import Attendance, Grade, Student
from .models import Course, Enrollment, Student
from .models import Attendance
from .models import Student, Course, Attendance
from .models import Student
from django.shortcuts import render, redirect, get_object_or_404
from .models import Enrollment
from django.shortcuts import get_object_or_404, redirect, render
from datetime import date



# Home Page
def home(request):
    return render(request, 'home.html')


# Register Page
def register_view(request):

    if request.method == "POST":

        fullname = request.POST.get('name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration Successful")
        return redirect('login')

    return render(request, 'register.html')


# Login Page
def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_superuser:
               return redirect('admin_dashboard')

            elif user.username.startswith('faculty_'):
                return redirect('faculty_dashboard')

            else:
                return redirect('student_dashboard')

        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'login.html')


# Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# Admin Dashboard
def admin_dashboard(request):

    context = {
        'students': Student.objects.count(),
        'faculty': Faculty.objects.count(),
        'courses': Course.objects.count(),
        'enrollments': Enrollment.objects.count(),
    }

    return render(
        request,
        'admin_dashboard.html',
        context
    )


# Faculty Dashboard
def faculty_dashboard(request):
    return render(request, 'faculty_dashboard.html')


# Student Dashboard
def student_dashboard(request):
    return render(request, 'student_dashboard.html')


# Course List
def course_list(request):
    courses=Course.objects.all()
    return render(request, 'course_list.html',{'courses':courses})


# Add Course
def add_course(request):
    faculties = Faculty.objects.all()

    if request.method == 'POST':

        faculty = Faculty.objects.get(
            id=request.POST['faculty']
        )

        Course.objects.create(
            course_name=request.POST['course_name'],
            course_code=request.POST['course_code'],
            credits=request.POST['credits'],
            faculty=faculty
        )

        return redirect('course_list')

    return render(request, 'course_form.html', {
        'faculties': faculties
    })



# Enrollment
def enrollment(request):

    student = Student.objects.first()

    if request.method == "POST":
        course_id=request.POST.get('course')
        course = Course.objects.get(id=course_id)

        Enrollment.objects.create(
            student=student,
            course=course,
            date_enrolled=date.today()   # 🔥 FIX ADDED
        )

    courses = Course.objects.all()

    enrollments = Enrollment.objects.filter(student=student)

    return render(request, 'enrollment.html', {
        'courses': courses,
        'enrollments': enrollments
    })


# Attendance

def attendance(request):

    students = Student.objects.all()
    courses = Course.objects.all()

    attendance_records = Attendance.objects.all()

    if request.method == "POST":

        course_id = request.POST.get('course')
        date = request.POST.get('date')

        course = Course.objects.get(id=course_id)

        for student in students:

            status = request.POST.get(
                f"status_{student.id}"
            )
            print(student.id, status)

            if status:

                Attendance.objects.create(
        student=student,
        course=course,
        date=date,
        status=status
    )
        print("Saved:", student.name, status)

        return redirect('attendance')

    return render(request,'attendance.html',{
    'students': students,
    'courses': courses,
    'attendance_records': attendance_records,
})

# Grades
def grades(request):

    students = Student.objects.all()
    courses = Course.objects.all()

    if request.method == "POST":

        course = Course.objects.get(
            id=request.POST['course']
        )

        for student in students:

            marks = request.POST.get(
                f"marks_{student.id}"
            )

            grade_value = request.POST.get(
                f"grade_{student.id}"
            )

            if marks and grade_value:

                Grade.objects.create(
                    student=student,
                    course=course,
                    marks=marks,
                    grade=grade_value
                )

        return redirect('grades')

    return render(
        request,
        'grade.html',
        {
            'students': students,
            'courses': courses
        }
    )
def course_update(request, id):
    course = get_object_or_404(Course, id=id)
    faculties = Faculty.objects.all()

    if request.method == "POST":
        course.course_name = request.POST['course_name']
        course.course_code = request.POST['course_code']
        course.credits = request.POST['credits']

        faculty = Faculty.objects.get(
            id=request.POST['faculty']
        )

        course.faculty = faculty
        course.save()

        return redirect('course_list')

    return render(
        request,
        'course_form.html',
        {
            'course': course,
            'faculties': faculties
        }
    )


def course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list') 
def attendance_view(request):

    student = Student.objects.first()

    attendance_records = Attendance.objects.filter(
        student=student
    )

    return render(
        request,
        'attendance_view.html',
        {'attendance_records': attendance_records}
    )


def grades_view(request):

    student = Student.objects.first()

    grades = Grade.objects.filter(
        student=student
    )

    return render(
        request,
        'grades_view.html',
        {'grades': grades}
    )  



def attendance_update(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    if request.method == "POST":

        attendance.status = request.POST['status']
        attendance.save()

        return redirect('attendance')

    return render(
        request,
        'attendance_update.html',
        {
            'attendance': attendance
        }
    ) 
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {
        'students': students
    })


def faculty_list(request):
    faculties = Faculty.objects.all()
    return render(request, 'faculty_list.html', {
        'faculties': faculties
    })


def enrollment_list(request):
    enrollments = Enrollment.objects.all()
    return render(request, 'enrollment_list.html', {
        'enrollments': enrollments
    })


def attendance_list(request):
    attendance_records = Attendance.objects.all()
    print("Records =", attendance_records)
    return render(request, 'attendance_list.html', {
        'attendance_records': attendance_records
    })


def grade_list(request):
    grades = Grade.objects.all()
    return render(request, 'grade_list.html', {
        'grades': grades
    })          
def student_list(request):

    students = Student.objects.all()

    return render(
        request,
        'student_list.html',
        {'students': students}
    )


def add_student(request):

    if request.method == "POST":

        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            department=request.POST['department'],
            semester=request.POST['semester']
        )

        return redirect('student_list')

    return render(
        request,
        'student_form.html'
    )


def student_update(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == "POST":

        student.name = request.POST['name']
        student.email = request.POST['email']
        student.department = request.POST['department']
        student.semester = request.POST['semester']

        student.save()

        return redirect('student_list')

    return render(
        request,
        'student_form.html',
        {'student': student}
    )


def student_delete(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    student.delete()

    return redirect('student_list')
def faculty_list(request):

    faculties = Faculty.objects.all()

    return render(
        request,
        'faculty_list.html',
        {'faculties': faculties}
    )


def add_faculty(request):

    if request.method == "POST":
        Faculty.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            department=request.POST.get('department')
        )
        return redirect('faculty_list')

    return render(request, 'add_faculty.html')




def faculty_update(request, id):

    faculty = get_object_or_404(Faculty, id=id)

    if request.method == "POST":
        faculty.name = request.POST.get('name')
        faculty.email = request.POST.get('email')
        faculty.department = request.POST.get('department')
        faculty.save()

        return redirect('faculty_list')

    return render(request, 'faculty_update.html', {
        'faculty': faculty
    })


def faculty_delete(request, id):

    faculty = get_object_or_404(Faculty, id=id)

    if request.method == "POST":
        faculty.delete()
        return redirect('faculty_list')

    return render(request, 'faculty_delete.html', {
        'faculty': faculty
    })

def enrollment_list(request):
    enrollments = Enrollment.objects.all()

    return render(
        request,
        'enrollment_list.html',
        {'enrollments': enrollments}
    )   
def attendance_list(request):
    attendance_records = Attendance.objects.all()

    return render(
        request,
        'attendance_list.html',
        {'attendance_records': attendance_records}
    )


def grade_list(request):
    grades = Grade.objects.all()

    return render(
        request,
        'grade_list.html',
        {'grades': grades}
    ) 
def add_enrollment(request):

    if request.method == "POST":
        Enrollment.objects.create(
            student_id=request.POST.get('student'),
            course_id=request.POST.get('course')
        )
        return redirect('enrollment_list')

    return render(request, 'add_enrollment.html', {
        'students': Student.objects.all(),
        'courses': Course.objects.all()
    })
def enrollment_list(request):
    enrollments = Enrollment.objects.all()
    return render(request, 'enrollment_list.html', {
        'enrollments': enrollments
    })    