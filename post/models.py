from django.db import models
import datetime
from django.utils import timezone
from django.db.models.functions import Now
from django.contrib.auth.models import User
from ckeditor_uploader.fields import RichTextUploadingField
#from
class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.RESTRICT)
    post_header = models.CharField(max_length=64)
    pub_date = models.DateTimeField("date published", default=Now())
    post_text = RichTextUploadingField(max_length=2000)
#    post_text = models.CharField(max_length=2000)
    def __str__(self):
        return self.post_text
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.RESTRICT)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    pub_date = models.DateTimeField("date published", default=Now())
    comment_text = RichTextUploadingField(max_length=2000)
    def __str__(self):
        return self.comment_text
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)
'''class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)
    def __str__(self):
        return self.choice_text'''
