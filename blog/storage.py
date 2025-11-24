"""
Custom storage backend for Django CKEditor 5
"""
import os
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from urllib.parse import urljoin


class CKEditor5Storage(FileSystemStorage):
    """
    Custom storage for django_ckeditor_5 image uploads.
    Stores files in MEDIA_ROOT/ckeditor5/
    """
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.location = os.path.join(settings.MEDIA_ROOT, "ckeditor5")
        self.base_url = urljoin(settings.MEDIA_URL, "ckeditor5/")
