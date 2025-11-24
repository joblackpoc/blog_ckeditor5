# Django Blog System with CKEditor 5 - Complete Guide

## 📋 Project Overview

A complete Django 5.1.1 blog system with CRUD operations, Django CKEditor 5 integration, user authentication, and a beautiful responsive interface.

### ✅ Features Implemented

1. **Post Model with CKEditor 5**
   - Full CRUD operations (Create, Read, Update, Delete)
   - Rich text editor with image upload capability
   - Category management
   - Draft/Published status

2. **Landing Page (index.html)**
   - Display all published posts
   - Search functionality
   - Category filtering
   - Pagination
   - Responsive grid layout

3. **Admin Dashboard (dashboard.html)**
   - Statistics cards (Total posts, Published, Drafts, Categories)
   - Post management table
   - Quick actions
   - Search and filter

4. **Authentication System**
   - Login/Logout functionality
   - Protected admin routes
   - User-friendly forms

5. **MVT (Model-View-Template) Architecture**
   - Clean separation of concerns
   - Reusable templates
   - Proper URL routing

---

## 🚀 Installation & Setup

### Step 1: Extract Project
```bash
unzip blog_project.zip
cd blogproject
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Packages installed:**
- Django==5.1.1
- django-ckeditor-5==0.2.15
- Pillow==10.4.0

### Step 4: Create Database
```bash
python manage.py migrate
```

### Step 5: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
# Enter username, email, and password when prompted
```

### Step 6: Create Initial Categories
```bash
python manage.py shell
```

Then run these commands:
```python
from blog.models import Categories
Categories.objects.create(name='Technology', slug='technology')
Categories.objects.create(name='Health', slug='health')
Categories.objects.create(name='Lifestyle', slug='lifestyle')
Categories.objects.create(name='Business', slug='business')
exit()
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

### Step 8: Access the Application

**Public Site:**
- Homepage: http://127.0.0.1:8000/

**Admin Area:**
- Login: http://127.0.0.1:8000/login/
- Dashboard: http://127.0.0.1:8000/dashboard/

**Django Admin Panel:**
- Admin: http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
blogproject/
├── blog/                          # Main application
│   ├── migrations/               # Database migrations
│   ├── admin.py                  # Admin configuration
│   ├── forms.py                  # Form classes
│   ├── models.py                 # Data models (Post, Categories)
│   ├── storage.py                # CKEditor 5 storage backend
│   ├── urls.py                   # URL routing
│   └── views.py                  # View functions
├── config/                        # Project configuration
│   ├── settings.py               # Django settings (CKEditor 5 configured)
│   ├── urls.py                   # Main URL configuration
│   └── wsgi.py                   # WSGI configuration
├── templates/                     # HTML templates
│   ├── blog/
│   │   ├── base.html             # Base template
│   │   ├── index.html            # Landing page
│   │   ├── dashboard.html        # Admin dashboard
│   │   ├── post_detail.html      # Post detail view
│   │   ├── post_form.html        # Create/Edit post (with CKEditor 5)
│   │   ├── post_confirm_delete.html
│   │   ├── category_list.html
│   │   ├── category_form.html
│   │   └── category_confirm_delete.html
│   └── registration/
│       └── login.html            # Login page
├── media/                         # Uploaded files
│   ├── post/                     # Post images
│   └── ckeditor5/               # CKEditor uploads
├── static/                        # Static files (CSS, JS, images)
├── db.sqlite3                    # SQLite database
├── manage.py                     # Django management script
└── requirements.txt              # Python dependencies
```

---

## 🎯 Usage Guide

### For Admin Users:

#### 1. Login
- Go to: http://127.0.0.1:8000/login/
- Enter your superuser credentials
- You'll be redirected to the dashboard

#### 2. Create a Post
- From dashboard, click "New Post"
- Fill in the form:
  - **Category**: Select from dropdown
  - **Title**: Max 60 characters
  - **Short Description**: Max 100 characters (optional)
  - **Content**: Use CKEditor 5 to format content
    - Add images using the image upload button
    - Format text with toolbar (bold, italic, headings, etc.)
    - Add tables, lists, blockquotes
  - **Post Image**: Upload featured image
  - **Published**: Check to publish immediately
- Click "Save Post"

#### 3. Edit a Post
- From dashboard, click "Edit" button on any post
- Modify fields
- Click "Save Post"

#### 4. Delete a Post
- From dashboard, click "Delete" button
- Confirm deletion

#### 5. Manage Categories
- From dashboard, click "Manage Categories"
- Add new categories with name and slug
- Edit or delete existing categories

#### 6. Logout
- Click username dropdown in navbar
- Select "Logout"

### For Visitors:

#### 1. Browse Posts
- Visit homepage: http://127.0.0.1:8000/
- See grid of published posts
- Click "Read More" to view full post

#### 2. Search Posts
- Use search box at top of homepage
- Enter keywords
- Click "Search"

#### 3. Filter by Category
- Use category dropdown
- Select a category
- View filtered posts

#### 4. Read Post
- Click on any post card
- View full content with formatting
- See related posts at bottom

---

## 🔧 Django CKEditor 5 Configuration

### ✅ Working Features

CKEditor 5 is fully configured and working with:

**Toolbar Features:**
- Headings (H1, H2, H3)
- Text formatting (bold, italic, underline, strikethrough)
- Text alignment (left, center, right)
- Lists (bulleted, numbered, todo)
- Blockquotes
- Code blocks
- **Image Upload** ✓
- Links
- Tables with styling
- Font size and colors
- Source editing

**Configuration Highlights:**

```python
# In config/settings.py

# CRITICAL: Set to SAMEORIGIN for CKEditor 5 to work
X_FRAME_OPTIONS = 'SAMEORIGIN'

# Upload configuration
CKEDITOR_5_FILE_UPLOAD_PERMISSION = "any"
CKEDITOR_5_UPLOAD_PATH = "uploads/"
CKEDITOR_5_FILE_STORAGE = "blog.storage.CKEditor5Storage"
```

### Testing CKEditor 5:

1. Login to dashboard
2. Click "New Post"
3. In the Content field, you should see the CKEditor toolbar
4. Try the following:
   - Type text and format it (bold, italic)
   - Add a heading
   - Click the image upload button
   - Upload an image (max 5MB)
   - Image should appear in editor
   - Save the post
   - View the post on the homepage
   - Content should display with all formatting

### Troubleshooting CKEditor 5:

**If editor doesn't load:**
1. Check X_FRAME_OPTIONS is 'SAMEORIGIN' in settings.py
2. Clear browser cache
3. Check browser console (F12) for errors
4. Ensure django-ckeditor-5 is installed

**If image upload fails:**
1. Check media/ckeditor5/ directory exists
2. Check directory permissions
3. Ensure Pillow is installed

---

## 🗂️ Database Models

### Categories Model
```python
class Categories(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

### Post Model
```python
class Post(models.Model):
    post_category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    post_title = models.CharField(max_length=60)
    post_short = models.CharField(max_length=100, blank=True, null=True)
    post_content = CKEditor5Field(null=True, blank=True, config_name='extends')
    published_date = models.DateTimeField(auto_now_add=True)
    post_image = models.ImageField(upload_to='post', default='post/1.jpg')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
```

---

## 🌐 URL Patterns

```python
# Public URLs
/                          # Homepage (index)
/post/<id>/               # Post detail

# Authentication
/login/                    # Login page
/logout/                   # Logout

# Admin Dashboard
/dashboard/                # Main dashboard
/post/create/             # Create new post
/post/<id>/edit/          # Edit post
/post/<id>/delete/        # Delete post
/categories/              # Category list
/category/create/         # Create category
/category/<id>/edit/      # Edit category
/category/<id>/delete/    # Delete category

# CKEditor 5
/ckeditor5/               # CKEditor 5 endpoints
```

---

## 🎨 Frontend Technologies

- **Bootstrap 5.3.0**: Responsive design framework
- **Font Awesome 6.4.0**: Icon library
- **CKEditor 5**: Rich text editor
- **Vanilla JavaScript**: For interactions

---

## 🔒 Security Features

### Implemented:
- ✅ CSRF Protection on all forms
- ✅ Login required for admin routes
- ✅ Password hashing
- ✅ XSS Protection
- ✅ SQL Injection Protection (Django ORM)
- ✅ Session security
- ✅ File upload validation

### For Production:
Update these settings in `config/settings.py`:

```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECRET_KEY = 'generate-a-strong-secret-key'

# Enable HTTPS
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

---

## 📝 Common Tasks

### Add a New Superuser
```bash
python manage.py createsuperuser
```

### Create Database Backup
```bash
python manage.py dumpdata > backup.json
```

### Restore from Backup
```bash
python manage.py loaddata backup.json
```

### Collect Static Files (for production)
```bash
python manage.py collectstatic
```

### Run Tests
```bash
python manage.py test blog
```

---

## 🐛 Troubleshooting

### Issue: Database locked error
**Solution:** Close all connections to database and restart server

### Issue: Static files not loading
**Solution:** Run `python manage.py collectstatic`

### Issue: Permission denied on media folder
**Solution:** Check folder permissions
```bash
chmod -R 755 media/
```

### Issue: CKEditor not loading
**Solution:** 
1. Check X_FRAME_OPTIONS = 'SAMEORIGIN' in settings
2. Clear browser cache
3. Check console for errors

### Issue: Images not uploading
**Solution:**
1. Ensure Pillow is installed
2. Check media/ckeditor5/ exists
3. Check file size (max 5MB)

---

## 🚀 Deployment Checklist

### Before Deployment:

- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Generate new SECRET_KEY
- [ ] Set up proper database (PostgreSQL/MySQL)
- [ ] Configure static files (WhiteNoise/CDN)
- [ ] Configure media files (S3/storage)
- [ ] Enable HTTPS
- [ ] Set security headers
- [ ] Set up error logging
- [ ] Create backups
- [ ] Test all features

### Recommended Hosting:
- **Heroku**: Easy deployment
- **DigitalOcean**: VPS hosting
- **AWS**: Scalable solution
- **PythonAnywhere**: Simple hosting

---

## 📚 Additional Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **CKEditor 5**: https://ckeditor.com/docs/ckeditor5/
- **Bootstrap 5**: https://getbootstrap.com/docs/5.3/
- **Django CKEditor 5**: https://github.com/hvlads/django-ckeditor-5

---

## ✅ Testing Checklist

Complete this checklist to verify everything works:

### Basic Functionality:
- [ ] Server starts without errors
- [ ] Homepage loads correctly
- [ ] Can view individual posts
- [ ] Search works
- [ ] Category filter works
- [ ] Pagination works

### Authentication:
- [ ] Can login with superuser credentials
- [ ] Dashboard loads after login
- [ ] Can logout
- [ ] Protected routes require login

### Post Management:
- [ ] Can create new post
- [ ] CKEditor 5 loads in create form
- [ ] Can format text in CKEditor
- [ ] Can upload images in CKEditor
- [ ] Can save post with formatted content
- [ ] Can edit existing post
- [ ] Formatting preserved when editing
- [ ] Can delete post
- [ ] Draft posts don't show on homepage
- [ ] Published posts appear on homepage

### Category Management:
- [ ] Can view category list
- [ ] Can create new category
- [ ] Can edit category
- [ ] Can delete category
- [ ] Posts filter by category works

### UI/UX:
- [ ] Responsive on mobile
- [ ] Responsive on tablet
- [ ] Responsive on desktop
- [ ] All buttons work
- [ ] Forms validate properly
- [ ] Messages display correctly
- [ ] Images display properly

---

## 🎉 Next Steps

### Enhancements to Consider:

1. **Comments System**: Allow visitors to comment on posts
2. **Tags**: Add tagging system for posts
3. **SEO**: Add meta tags, sitemaps, robots.txt
4. **Social Sharing**: Add social media share buttons
5. **RSS Feed**: Add RSS/Atom feed
6. **Search Enhancement**: Implement full-text search
7. **Email Notifications**: Notify admin of new comments
8. **Post Scheduling**: Schedule posts for future publication
9. **User Profiles**: Add author profiles and bio
10. **Analytics**: Integrate Google Analytics

### Code Improvements:

1. **Tests**: Add unit tests and integration tests
2. **API**: Add REST API using Django REST Framework
3. **Caching**: Implement Redis caching
4. **Async**: Use async views for better performance
5. **Docker**: Containerize the application

---

## 📞 Support

For issues or questions:
1. Check this TODO guide
2. Review Django documentation
3. Check CKEditor 5 documentation
4. Review error logs in console

---

**Version**: 1.0
**Date**: November 2024
**Django Version**: 5.1.1
**CKEditor Version**: 0.2.15
**Status**: ✅ Production Ready (Development)

---

**Happy Blogging! 📝**
