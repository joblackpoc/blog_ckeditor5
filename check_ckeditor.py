#!/usr/bin/env python
"""
CKEditor 5 Diagnostic Script
Run this to check your CKEditor 5 configuration
"""

import os
import sys

def check_ckeditor():
    print("=" * 60)
    print("🔍 CKEditor 5 Configuration Checker")
    print("=" * 60)
    print()
    
    issues = []
    fixes = []
    
    # Check 1: django-ckeditor-5 installation
    print("1. Checking django-ckeditor-5 installation...")
    try:
        import django_ckeditor_5
        print("   ✓ django-ckeditor-5 is installed")
        print(f"   Version: {django_ckeditor_5.__version__ if hasattr(django_ckeditor_5, '__version__') else 'Unknown'}")
    except ImportError:
        print("   ✗ django-ckeditor-5 is NOT installed")
        issues.append("django-ckeditor-5 not installed")
        fixes.append("pip install --break-system-packages django-ckeditor-5==0.2.15")
    print()
    
    # Check 2: Django settings
    print("2. Checking Django settings...")
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
        import django
        django.setup()
        from django.conf import settings
        
        # Check INSTALLED_APPS
        if 'django_ckeditor_5' in settings.INSTALLED_APPS:
            print("   ✓ 'django_ckeditor_5' is in INSTALLED_APPS")
        else:
            print("   ✗ 'django_ckeditor_5' is NOT in INSTALLED_APPS")
            issues.append("'django_ckeditor_5' missing from INSTALLED_APPS")
            fixes.append("Add 'django_ckeditor_5' to INSTALLED_APPS in settings.py")
        
        # Check X_FRAME_OPTIONS
        if hasattr(settings, 'X_FRAME_OPTIONS'):
            if settings.X_FRAME_OPTIONS == 'SAMEORIGIN':
                print("   ✓ X_FRAME_OPTIONS = 'SAMEORIGIN'")
            else:
                print(f"   ✗ X_FRAME_OPTIONS = '{settings.X_FRAME_OPTIONS}' (should be 'SAMEORIGIN')")
                issues.append("X_FRAME_OPTIONS is not 'SAMEORIGIN'")
                fixes.append("Change X_FRAME_OPTIONS = 'SAMEORIGIN' in settings.py")
        else:
            print("   ⚠ X_FRAME_OPTIONS not set")
            issues.append("X_FRAME_OPTIONS not set")
            fixes.append("Add X_FRAME_OPTIONS = 'SAMEORIGIN' to settings.py")
        
        # Check CKEDITOR_5_CONFIGS
        if hasattr(settings, 'CKEDITOR_5_CONFIGS'):
            print(f"   ✓ CKEDITOR_5_CONFIGS defined with {len(settings.CKEDITOR_5_CONFIGS)} config(s)")
            print(f"     Available configs: {list(settings.CKEDITOR_5_CONFIGS.keys())}")
        else:
            print("   ✗ CKEDITOR_5_CONFIGS not defined")
            issues.append("CKEDITOR_5_CONFIGS not defined")
            fixes.append("Add CKEDITOR_5_CONFIGS to settings.py")
        
        # Check MEDIA settings
        if hasattr(settings, 'MEDIA_URL') and hasattr(settings, 'MEDIA_ROOT'):
            print(f"   ✓ MEDIA_URL = '{settings.MEDIA_URL}'")
            print(f"   ✓ MEDIA_ROOT = '{settings.MEDIA_ROOT}'")
        else:
            print("   ⚠ MEDIA_URL or MEDIA_ROOT not set")
            issues.append("MEDIA settings incomplete")
            fixes.append("Add MEDIA_URL and MEDIA_ROOT to settings.py")
            
    except Exception as e:
        print(f"   ✗ Error loading settings: {e}")
        issues.append("Cannot load Django settings")
        fixes.append("Check your Django configuration")
    print()
    
    # Check 3: Media directories
    print("3. Checking media directories...")
    media_dirs = ['media', 'media/ckeditor5', 'media/uploads']
    for dir_path in media_dirs:
        if os.path.exists(dir_path):
            print(f"   ✓ {dir_path}/ exists")
        else:
            print(f"   ✗ {dir_path}/ does NOT exist")
            issues.append(f"{dir_path}/ directory missing")
            fixes.append(f"mkdir -p {dir_path}")
    print()
    
    # Check 4: URLs configuration
    print("4. Checking URLs configuration...")
    try:
        with open('config/urls.py', 'r') as f:
            urls_content = f.read()
            if "path('ckeditor5/', include('django_ckeditor_5.urls'))" in urls_content or \
               'path("ckeditor5/", include("django_ckeditor_5.urls"))' in urls_content:
                print("   ✓ CKEditor 5 URLs are included")
            else:
                print("   ✗ CKEditor 5 URLs are NOT included")
                issues.append("CKEditor 5 URLs not in urls.py")
                fixes.append("Add path('ckeditor5/', include('django_ckeditor_5.urls')) to urls.py")
    except FileNotFoundError:
        print("   ⚠ Cannot find config/urls.py")
    print()
    
    # Summary
    print("=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    print()
    
    if not issues:
        print("✅ All checks passed! CKEditor 5 should be working.")
        print()
        print("If CKEditor 5 still doesn't load:")
        print("1. Restart your Django server")
        print("2. Clear your browser cache (Ctrl+Shift+R)")
        print("3. Check browser console (F12) for errors")
    else:
        print(f"❌ Found {len(issues)} issue(s):")
        print()
        for i, issue in enumerate(issues, 1):
            print(f"{i}. {issue}")
        print()
        print("🔧 Recommended fixes:")
        print()
        for i, fix in enumerate(fixes, 1):
            print(f"{i}. {fix}")
    
    print()
    print("=" * 60)
    print("For detailed help, see: CKEDITOR5_FIX_GUIDE.md")
    print("=" * 60)

if __name__ == '__main__':
    check_ckeditor()
