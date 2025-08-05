from django.db import models
from django.contrib.auth import get_user_model

from apps.mainapp.models.authmodel import User
from apps.mainapp.models.basemodel import BaseModel
from apps.master.models import InterviewStatus
from apps.job_posting.models import JobPosting


User = get_user_model()

class InterviewSession(BaseModel):
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, related_name='candidate_sessions')
    interviewer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='interviewer_sessions')
    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE)
    scheduled_time = models.DateTimeField()
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    status = models.ForeignKey(InterviewStatus, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"Interview for {self.candidate.email} as {self.job_role}"


class InterviewQuestion(models.Model):
    QUESTION_TYPES = (
        ('technical', 'Technical'),
        ('behavioral', 'Behavioral'),
        ('system_design', 'System Design'),
        ('coding', 'Coding'),
    )

    session = models.ForeignKey(InterviewSession, on_delete=models.CASCADE, related_name='questions')
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES)
    question_text = models.TextField()
    ideal_answer = models.TextField(blank=True, null=True)
    asked_at = models.DateTimeField(auto_now_add=True)
    time_limit = models.PositiveIntegerField(help_text="Time limit in seconds", default=180)

    def __str__(self):
        return f"{self.get_question_type_display()} question for session #{self.session.id}"


class InterviewAnswer(models.Model):
    question = models.OneToOneField(InterviewQuestion, on_delete=models.CASCADE, related_name='answer')
    transcript = models.TextField(blank=True)
    audio_response = models.FileField(upload_to='interview_answers/', blank=True, null=True)
    feedback = models.TextField(blank=True)
    score = models.PositiveIntegerField(default=0)
    answered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Answer for question #{self.question.id}"

