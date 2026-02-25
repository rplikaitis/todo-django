from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from PIL import Image


# Create your models here.

class CustomUser(AbstractUser):
    photo = models.ImageField(upload_to="profile_pics", null=True, blank=True)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.photo:
            img = Image.open(self.photo.path)
            min_side = min(img.width, img.height)
            left = (img.width - min_side) // 2
            top = (img.height - min_side) // 2
            right = left + min_side
            bottom = top + min_side
            img = img.crop((left, top, right, bottom))
            img = img.resize((300, 300), Image.LANCZOS)
            img.save(self.photo.path)


class Task(models.Model):
    STATUS = (
        ('ip', 'In Progress'),
        ('c', 'Completed'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField(verbose_name="Description", max_length=2000)
    user = models.ForeignKey('list.CustomUser', on_delete=models.SET_NULL, null=True, blank=True)
    date_created = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS, default='ip')

    def is_overdue(self):
        return self.due_date and timezone.now().date() > self.due_date

    def __str__(self):
        return self.title


