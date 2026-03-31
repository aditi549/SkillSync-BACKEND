from django.db import models

class User(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)

    # 👇 ADD THESE
    career_goal = models.CharField(max_length=100, null=True, blank=True)
skills = models.TextField(null=True, blank=True)