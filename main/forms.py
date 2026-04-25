from django import forms
from django.core.validators import ValidationError

from .models import Book, Category,Comment


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        # fields = '__all__'
        # fields = ['name', 'text', 'price', 'image', 'category', 'published']
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                # 'style': 'width: 500px; padding: 10px; border-radius: 10px;'
                'class': 'form-control'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                # 'placeholder': 'Matni'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'category': forms.Select(attrs={
                'class': 'form-select'
            }),
            'published': forms.CheckboxInput(attrs={
                'class': 'checkbox-inline'
            })
        }


    def clean_price(self):
        price=self.cleaned_data.get('price')
        if price<=0:
            raise ValidationError('narx noldan katta bolishi kerak')
        return price


    def clean_name(self):
        name=self.cleaned_data.get('name')
        if not name.islower():
            raise ValidationError('katta harf bolioshi kerak')
        return name


    # def clean(self):
    #     cleaned_data=super().clean()
    #     price=cleaned_data.get('price')
    #     if price<=0:
    #         raise ValidationError('narx noldan katta bolishi kerak')
    #
    #     name=cleaned_data.get('name')
    #     if not name.islower():
    #         raise ValidationError('kitob nomi kichik harflarda bolishi kerak')


class CommentForm(forms.Form):
    text=forms.CharField(max_length=250)