from django.db import models
from django.contrib.auth.models import User
#migrations takes python codes and turn it into a database

class Post(models.Model):
    title= models.CharField(max_length=70)
    body= models.TextField()
    slug= models.SlugField()
    date= models.DateTimeField(auto_now_add=True)#updating the time whenever the user changes anything
    banner = models.ImageField(default='fallback.png', blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=None)
    
    def __str__(self): #a method on the class
        return self.title
#a method is like a function excepy that is part of a class
    
#django ORM object relationa mapping done in the shelly
