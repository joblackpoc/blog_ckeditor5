from django.db import models
from django.contrib.auth.models import User
from django_ckeditor_5.fields import CKEditor5Field
from django.urls import reverse


class Categories(models.Model):
    """Category model for organizing posts"""
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Post(models.Model):
    """Post model with CKEditor 5 integration"""
    post_category = models.ForeignKey(Categories, on_delete=models.CASCADE, related_name='posts')
    post_title = models.CharField(max_length=60)
    post_short = models.CharField(max_length=100, blank=True, null=True)
    post_content = CKEditor5Field(null=True, blank=True, config_name='extends')
    published_date = models.DateTimeField(auto_now_add=True)
    post_image = models.ImageField(upload_to='post', default='post/1.jpg')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', null=True, blank=True)
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.post_title
    
    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'pk': self.pk})
