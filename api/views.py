from django.shortcuts import render
from django.http import JsonResponse
from students.models import Student


# manual way to serialize data
def StudentView(request):
    students = Student.objects.all()
    print(students)
    students_list = list(students.values())
    return JsonResponse(students_list, safe=False)



