from django.contrib import admin
from .models import Post, Categories


@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['post_title', 'post_category', 'author', 'published_date', 'is_published']
    list_filter = ['post_category', 'is_published', 'published_date']
    search_fields = ['post_title', 'post_short', 'post_content']
    date_hierarchy = 'published_date'
    raw_id_fields = ['author']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('post_title', 'post_category', 'post_short', 'post_image')
        }),
        ('Content', {
            'fields': ('post_content',)
        }),
        ('Settings', {
            'fields': ('author', 'is_published')
        }),
    )
