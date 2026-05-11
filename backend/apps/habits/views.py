from django.shortcuts import redirect, render

# Create your views here.
from .models import Habit
from .forms import HabitForm

def home(request):
    
    habits = Habit.objects.all()
    
    context = {
        'habits':habits
    }
    return render(request, 'habits/home.html', context)

def create_habit(request):
    
    form = HabitForm(request.POST or None)
    
    if form.is_valid():
        form.save()
        return redirect('home')
    
    context = {
        'form':form
    }
    return render(request, 'habits/create_habit.html', context)
