from django import forms
from django.forms import fields
#from formset.richtext.widgets RichTextArea
from .models import Post, Comment
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from ckeditor_uploader.fields import RichTextUploadingField
# creating a form
class MyCKEditorUploadingWidget(CKEditorUploadingWidget):
   template_name = "templates/custom_ckeditor/widget.html"
class PostCreateForm(forms.Form):
    post_header = forms.CharField(max_length = 64)
    post_text = forms.CharField(widget = CKEditorUploadingWidget())
class CommentCreateForm(forms.Form):
    comment_text = forms.CharField(widget = CKEditorUploadingWidget())
'''class PostCreateForm(forms.Form):
    class Meta:
        model = Post
        fields = ['post_header', 'post_text']
        widgets = {
            'post_header': forms.TextInput(attrs={'class': 'form-control'}),
            'post_text' : forms.Textarea()

        }'''
