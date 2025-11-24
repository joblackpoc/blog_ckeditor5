#!/usr/bin/env python3
"""
Automatic CKEditor 5 Fix Script
This script automatically fixes common CKEditor 5 issues

Usage: python auto_fix_ckeditor.py
"""

import os
import sys
import shutil
from pathlib import Path


def print_header(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def print_step(step_num, text):
    print(f"\n[Step {step_num}] {text}")


def print_success(text):
    print(f"  ✓ {text}")


def print_error(text):
    print(f"  ✗ {text}")


def print_warning(text):
    print(f"  ⚠ {text}")


def main():
    print_header("🔧 CKEditor 5 Automatic Fix Script")
    
    # Check if we're in the right directory
    if not os.path.exists('manage.py'):
        print_error("Error: manage.py not found!")
        print("  Please run this script from your Django project root directory.")
        sys.exit(1)
    
    print_success("Found Django project")
    
    # Find settings file
    settings_files = []
    for root, dirs, files in os.walk('.'):
        if 'settings.py' in files and 'migrations' not in root:
            settings_files.append(os.path.join(root, 'settings.py'))
    
    if not settings_files:
        print_error("Could not find settings.py")
        sys.exit(1)
    
    settings_file = settings_files[0]
    print_success(f"Found settings.py: {settings_file}")
    
    # Step 1: Fix CKEDITOR_5_FILE_STORAGE
    print_step(1, "Checking CKEDITOR_5_FILE_STORAGE...")
    
    with open(settings_file, 'r', encoding='utf-8') as f:
        settings_content = f.read()
    
    original_content = settings_content
    fixed = False
    
    # Check if CKEDITOR_5_FILE_STORAGE is set
    if 'CKEDITOR_5_FILE_STORAGE' in settings_content:
        # Check if it's already commented
        if '# CKEDITOR_5_FILE_STORAGE' not in settings_content:
            # Comment it out
            settings_content = settings_content.replace(
                'CKEDITOR_5_FILE_STORAGE = "blog.storage.CKEditor5Storage"',
                '# CKEDITOR_5_FILE_STORAGE = "blog.storage.CKEditor5Storage"  # Auto-fixed by script'
            )
            fixed = True
            print_success("Commented out CKEDITOR_5_FILE_STORAGE (likely cause of issue)")
        else:
            print_success("CKEDITOR_5_FILE_STORAGE already commented out")
    else:
        print_warning("CKEDITOR_5_FILE_STORAGE not found in settings")
    
    # Check X_FRAME_OPTIONS
    print_step(2, "Checking X_FRAME_OPTIONS...")
    
    if "X_FRAME_OPTIONS = 'DENY'" in settings_content:
        settings_content = settings_content.replace(
            "X_FRAME_OPTIONS = 'DENY'",
            "X_FRAME_OPTIONS = 'SAMEORIGIN'  # Fixed by script"
        )
        fixed = True
        print_success("Changed X_FRAME_OPTIONS from 'DENY' to 'SAMEORIGIN'")
    elif "X_FRAME_OPTIONS = 'SAMEORIGIN'" in settings_content:
        print_success("X_FRAME_OPTIONS is correct (SAMEORIGIN)")
    else:
        print_warning("X_FRAME_OPTIONS not found, adding it...")
        # Add after CKEDITOR section
        if 'CKEDITOR_5_CONFIGS' in settings_content:
            settings_content = settings_content.replace(
                '# ==================== CKEDITOR 5 CONFIGURATION ====================',
                '# ==================== CKEDITOR 5 CONFIGURATION ====================\n\n'
                '# CRITICAL: Required for CKEditor 5 to load\n'
                "X_FRAME_OPTIONS = 'SAMEORIGIN'\n"
            )
            fixed = True
            print_success("Added X_FRAME_OPTIONS = 'SAMEORIGIN'")
    
    # Save fixed settings
    if fixed:
        # Create backup
        backup_file = settings_file + '.backup'
        shutil.copy2(settings_file, backup_file)
        print_success(f"Created backup: {backup_file}")
        
        # Write fixed content
        with open(settings_file, 'w', encoding='utf-8') as f:
            f.write(settings_content)
        print_success(f"Updated {settings_file}")
    
    # Step 3: Create media directories
    print_step(3, "Creating media directories...")
    
    media_dirs = [
        'media',
        'media/post',
        'media/ckeditor5',
        'media/uploads'
    ]
    
    for dir_path in media_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
        print_success(f"Created/verified: {dir_path}/")
    
    # Step 4: Create storage.py if needed
    print_step(4, "Checking blog/storage.py...")
    
    if os.path.exists('blog/storage.py'):
        print_success("blog/storage.py already exists")
    else:
        print_warning("blog/storage.py not found")
        print("  This is OK if CKEDITOR_5_FILE_STORAGE is commented out")
    
    # Step 5: Check package installation
    print_step(5, "Checking django-ckeditor-5 installation...")
    
    try:
        import django_ckeditor_5
        print_success("django-ckeditor-5 is installed")
    except ImportError:
        print_error("django-ckeditor-5 is NOT installed")
        print("  Run: pip install --break-system-packages django-ckeditor-5==0.2.15")
    
    # Summary
    print_header("📊 Fix Summary")
    
    if fixed:
        print("\n✅ Changes made:")
        print("  - Updated settings.py")
        print("  - Created backup: settings.py.backup")
        print("  - Created media directories")
        print("\n🔄 Next steps:")
        print("  1. Restart your Django server")
        print("  2. Clear browser cache (Ctrl+Shift+R)")
        print("  3. Navigate to Create Post page")
        print("  4. CKEditor should now load with toolbar!")
    else:
        print("\n✓ No changes needed - configuration looks good!")
        print("\n🔍 If CKEditor still doesn't load:")
        print("  1. Check browser console (F12) for errors")
        print("  2. Restart Django server")
        print("  3. Clear browser cache (Ctrl+Shift+R)")
        print("  4. Verify django-ckeditor-5 is installed")
    
    print("\n" + "=" * 60)
    print("For detailed help, see: CKEDITOR_DEBUG_ANALYSIS.md")
    print("=" * 60 + "\n")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nScript cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n✗ Error: {e}")
        sys.exit(1)
