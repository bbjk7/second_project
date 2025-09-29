from django.contrib import admin
from django.urls import path, re_path

from . import views

app_name = 'users'
urlpatterns = [

    path('register/', views.RegisterView.as_view(), name='register'),
    re_path(r'^usernames/(?P<username>[a-zA-Z0-9-_]{5,20})/count/$', views.UsernameCountView.as_view()),
    re_path(r'^mobiles/(?P<mobile>1[3-9-_]\d{9})/count/$', views.MobileCountView.as_view()),
]
