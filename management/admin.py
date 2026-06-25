from django.contrib import admin

from .models import (
    Student,
    Faculty,
    Course,
    Enrollment,
    Attendance,
    Grade
)

admin.site.register(Student)
admin.site.register(Faculty)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Attendance)
admin.site.register(Grade)
# Register your models here.
