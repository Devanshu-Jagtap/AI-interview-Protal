from django.db import models
from django.contrib.auth import get_user_model
from apps.interview.models import InterviewSession
from apps.mainapp.models.basemodel import BaseModel

User = get_user_model()
class EvaluationCriteria(BaseModel):
    name = models.CharField(max_length=100)
    description = models.TextField()
    weight = models.PositiveIntegerField(default=10, help_text="Weight in percentage")
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.weight}%)"


class InterviewEvaluation(BaseModel):
    session = models.OneToOneField(InterviewSession, on_delete=models.CASCADE, related_name='evaluation')
    evaluator = models.ForeignKey(User, on_delete=models.CASCADE)
    technical_skills = models.PositiveIntegerField(default=0)
    problem_solving = models.PositiveIntegerField(default=0)
    communication = models.PositiveIntegerField(default=0)
    cultural_fit = models.PositiveIntegerField(default=0)
    overall_score = models.PositiveIntegerField(default=0)
    feedback = models.TextField()
    recommendation = models.CharField(max_length=20, choices=(
        ('strong_hire', 'Strong Hire'),
        ('hire', 'Hire'),
        ('no_hire', 'No Hire'),
        ('strong_no_hire', 'Strong No Hire'),
    ))
    evaluated_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Calculate overall score (example calculation)
        self.overall_score = (
                self.technical_skills * 0.4 +
                self.problem_solving * 0.3 +
                self.communication * 0.2 +
                self.cultural_fit * 0.1
        )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Evaluation for {self.session.candidate.email} by {self.evaluator.email}"


class CodeEvaluation(BaseModel):
    # solution = models.OneToOneField('coding_assessment.CandidateSolution', on_delete=models.CASCADE,
    #                                 related_name='evaluation')
    code_quality = models.PositiveIntegerField(default=0)
    efficiency = models.PositiveIntegerField(default=0)
    correctness = models.PositiveIntegerField(default=0)
    readability = models.PositiveIntegerField(default=0)
    feedback = models.TextField()
    evaluated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Code evaluation for solution #{self.solution.id}"


