from django.db import models
from django.contrib.auth.models import User
from ckeditor_uploader.fields import RichTextUploadingField
from django_resized import ResizedImageField

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = RichTextUploadingField()
    pfp = ResizedImageField(size=[128, 128], upload_to = 'pfps/', default='pfps/placeholder.jpg', blank=True, null=True)
# Create your models here.
