from django import forms 
from .models import Book


class BookForm(forms.ModelForm):
    
    class Mata:
        
        model = Book
        
        
        fileds = ['title', 'author', 'publication_date']