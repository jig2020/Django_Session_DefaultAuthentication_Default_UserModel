from django import forms
from . import models

class CreatePost(forms.ModelForm):
    class Meta: #nested class
        model= models.Post
        fields = ['title', 'body', 'slug', 'banner']
        