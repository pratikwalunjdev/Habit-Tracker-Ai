from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('create/', create_habit, name='create_habit'),
]