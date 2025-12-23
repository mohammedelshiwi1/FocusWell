from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    

class comment(models.Model): 
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(post, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Comment by {self.user.username} on {self.post.title}'

class Problem(models.Model):
    title = models.CharField(max_length=200, verbose_name="اسم المشكلة")
    description = models.TextField(verbose_name="وصف المشكلة")
    solutions = models.TextField(verbose_name="الحلول")
    title_en = models.CharField(max_length=200, verbose_name="Problem Title (English)", blank=True)
    description_en = models.TextField(verbose_name="Problem Description (English)", blank=True)
    solutions_en = models.TextField(verbose_name="Solutions (English)", blank=True)

    def __str__(self):
        return self.title