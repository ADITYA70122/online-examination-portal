from django.db import models
from apps.exams.models import Exam


class Question(models.Model):

    QUESTION_TYPES = [
        ("MCQ", "Multiple Choice"),
        ("SHORT", "Short Answer"),
        ("LONG", "Long Answer"),
        ("CODE", "Coding"),
    ]

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    question_text = models.TextField()

    question_type = models.CharField(
        max_length=10,
        choices=QUESTION_TYPES,
        default="MCQ"
    )

    # Used for MCQ questions
    option_a = models.CharField(
        max_length=255,
        blank=True
    )
    option_b = models.CharField(
        max_length=255,
        blank=True
    )
    option_c = models.CharField(
        max_length=255,
        blank=True
    )
    option_d = models.CharField(
        max_length=255,
        blank=True
    )

    # For MCQ: A/B/C/D
    # For SHORT/LONG: later can contain/reference expected answer
    # For CODE: will later be replaced by test-case based evaluation
    correct_answer = models.TextField(
        blank=True
    )

    marks = models.PositiveIntegerField(
        default=1
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.question_text[:50]