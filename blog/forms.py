from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django_ckeditor_5.widgets import CKEditor5Widget
from .models import Post, Categories


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['post_category', 'post_short', 'post_title', 'post_content', 'post_image', 'is_published']  # Only 4 fields for testing
        widgets = {
            'post_category': forms.Select(attrs={'class': 'form-select'}),
            'post_short': forms.TextInput(attrs={'class': 'form-control'}),
            'post_title': forms.TextInput(attrs={'class': 'form-control'}),
            'post_content': CKEditor5Widget(config_name='default'),  # Use 'default' not 'extends'
            'post_image': forms.FileInput(attrs={'class': 'form-control'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            
        }


class CategoryForm(forms.ModelForm):
    """Form for creating and editing categories"""
    
    class Meta:
        model = Categories
        fields = ['name', 'slug']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Category name'
            }),
            'slug': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'category-slug'
            }),
        }


class LoginForm(AuthenticationForm):
    """Custom login form with Bootstrap styling"""
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
