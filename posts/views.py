from django.shortcuts import render
from django.http.response import HttpResponse


def hellow_world(r):
    return HttpResponse("<h1>Hello World</h1>")


def world(r):
    return HttpResponse("World class")

def my_name(r):
    name = 'Akram'
    return HttpResponse(f"hello {name}")


def say_name(r,name):

    return HttpResponse(f"hello {name}")