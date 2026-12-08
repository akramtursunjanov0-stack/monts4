from django.contrib import admin
from django.urls import path
from posts.views import hellow_world , world , my_name , say_name


urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello',hellow_world),
    path('world',world),
    path('name',my_name),
    path('name/<str:name>', say_name),
]
