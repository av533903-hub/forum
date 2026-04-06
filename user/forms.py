from django import forms
from django.forms import fields
from .models import Profile
from ckeditor_uploader.widgets import CKEditorUploadingWidget
from ckeditor_uploader.fields import RichTextUploadingField
class MyCKEditorUploadingWidget(CKEditorUploadingWidget):
   template_name = "templates/custom_ckeditor/widget.html"
class ProfileChangeForm(forms.ModelForm):
    #bio = forms.CharField(widget = CKEditorUploadingWidget())
    class Meta:
        model=Profile
        fields=['bio', 'pfp']
