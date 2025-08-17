from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def view_1(request:HttpRequest):
    return HttpResponse("It is view 1")

def view_2(request:HttpRequest):
    return HttpResponse("It is view 2")

def view_3(request:HttpRequest):
    return HttpResponse("It is view 3")