from django.db import models


class card(models.Model):
    image=models.FileField(upload_to="new/",max_length=250,default=None)
    title=models.CharField(max_length=10)
    paragraph=models.TextField()
