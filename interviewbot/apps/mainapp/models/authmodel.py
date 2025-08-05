import uuid

from django.contrib.auth.models import AbstractUser, PermissionsMixin,BaseUserManager
from django.db import models
from django.apps import apps

from .basemodel import BaseModel


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser,BaseModel):
    USER_TYPE_CHOICES = (
        ('CANDIDATE', 'Candidate'),
        ('INTERVIEWER', 'Interviewer'),
        ('ADMIN', 'Admin'),
        ('RECRUITER', 'Recruiter'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True)
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
    is_verified = models.BooleanField(default=False)
    last_active = models.DateTimeField(auto_now=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"{self.email} ({self.get_user_type_display()})"

def get_skill_model():
    Skill = apps.get_model('master', 'Skill')
    return Skill

class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    name = models.CharField( max_length=255)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profile_avatars/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    current_position = models.CharField(max_length=100, blank=True, null=True)
    current_company = models.CharField(max_length=100, blank=True, null=True)
    experience = models.ForeignKey(
        "master.Experience", on_delete=models.SET_NULL, null=True, blank=True
    )
    skills = models.ManyToManyField("master.Skill", blank=True)
    linkedin_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    portfolio_url = models.URLField(blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)

    def __str__(self):
        return f"{self.name}'s Profile"




