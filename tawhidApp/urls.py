from django.urls import path
from tawhidApp.views import *
urlpatterns = [
    path('register/', registerPage, name='register'),
    path('', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),
    path('home/', homePage, name='home'),
    path('teacher/', teacherProfile, name='teacher'),
    path('student/', studentProfile, name='student'),
]