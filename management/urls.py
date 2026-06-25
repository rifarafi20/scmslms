from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboards
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('faculty-dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),

    # Course Management
    path('courses/', views.course_list, name='course_list'),
    path('add-course/', views.add_course, name='add_course'),
    path('course-update/<int:id>/', views.course_update, name='course_update'),
    path('course-delete/<int:id>/', views.course_delete, name='course_delete'),

    # Student Management
    path('students/', views.student_list, name='student_list'),
    path('add-student/', views.add_student, name='add_student'),
    path('student-update/<int:id>/', views.student_update, name='student_update'),
    path('student-delete/<int:id>/', views.student_delete, name='student_delete'),

    # Enrollment
    path('enrollment/', views.enrollment, name='enrollment'),

    # Attendance
    path('attendance/', views.attendance, name='attendance'),
    path(
        'attendance-view/',
        views.attendance_view,
        name='attendance_view'
    ),
    path(
        'attendance-update/<int:id>/',
        views.attendance_update,
        name='attendance_update'
    ),

    # Grades
    path('grades/', views.grades, name='grades'),
    path(
        'grades-view/',
        views.grades_view,
        name='grades_view'
    ),
    path('faculty/', views.faculty_list, name='faculty_list'),
path('add-faculty/', views.add_faculty, name='add_faculty'),
path('faculty-update/<int:id>/', views.faculty_update, name='faculty_update'),
path('faculty-delete/<int:id>/', views.faculty_delete, name='faculty_delete'),
path(
    'enrollment-list/',
    views.enrollment_list,
    name='enrollment_list'
),
path('add-enrollment/', views.add_enrollment, name='add_enrollment'),
path(
    'attendance-list/',
    views.attendance_list,
    name='attendance_list'
),

path(
    'grade-list/',
    views.grade_list,
    name='grade_list'
),

]

