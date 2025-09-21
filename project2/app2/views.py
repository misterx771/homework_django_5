from django.shortcuts import render

from django.http import HttpResponse

def hello(request):
    return HttpResponse("Salom Dunyo from project 2")
