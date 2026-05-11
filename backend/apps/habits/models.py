from django.db import models

class Habit(models.Model):
    
    title = models.CharField(max_length=255)
    
    description = models.TextField(blank=True)
    
    completed = models.BooleanField(default=False)
    
    streak = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    
    
