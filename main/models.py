# models.py
from django.db import models

class Material(models.Model):
    CATEGORY_CHOICES = (
        ('video', 'Learning Video'),
        ('note', 'Note'),
        ('past_paper', 'Past Paper'),
    )

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True, null=True)
    thumbnail = models.ImageField(upload_to='materials/thumbnails/', blank=True, null=True)
    file = models.FileField(upload_to='materials/files/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"
