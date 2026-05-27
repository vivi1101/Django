from django.db import models

# Bookモデルを定義
class Book(models.Model):
    title = models.CharField(max_length=20)
    
    auther = models.CharField(max_length=10)
    
    publication_date =models.DateField()
    
    def __str__(self):
        return self.title
