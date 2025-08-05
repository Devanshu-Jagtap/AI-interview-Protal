from django.db import models

from apps.mainapp.models.authmodel import User
from apps.mainapp.models.basemodel import BaseModel
from apps.master.models import Skill,Experience
# Create your models here.

class JobPosting(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    skills_required = models.ManyToManyField(Skill)
    experience_required = models.ForeignKey(Experience, on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'admin'})
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
