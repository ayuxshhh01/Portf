from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *

# Create your views here.
def home(request):
  queryset=Project.objects.all()
  # stack=queryset.first.project_stack.all()
  # print(stack)
  # stack=Project.project_stack.all()
  return render(request,'index.html',{'queryset':queryset})