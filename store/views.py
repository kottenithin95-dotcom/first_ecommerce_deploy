

from django.shortcuts import render,redirect

from store.models import college_student_details

from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login

def display_front(request):
    data=college_student_details.objects.all()

    return render(request,'home.html',{'data':data})


