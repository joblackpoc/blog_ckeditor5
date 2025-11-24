from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Categories
from .forms import PostForm, CategoryForm, LoginForm


# ==================== PUBLIC VIEWS ====================

def index(request):
    """Landing page showing all published posts"""
    posts = Post.objects.filter(is_published=True)
    categories = Categories.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        posts = posts.filter(
            Q(post_title__icontains=search_query) | 
            Q(post_short__icontains=search_query)
        )
    
    # Category filter
    category_slug = request.GET.get('category', '')
    if category_slug:
        posts = posts.filter(post_category__slug=category_slug)
    
    # Pagination
    paginator = Paginator(posts, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_slug,
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, pk):
    """Display single post detail"""
    post = get_object_or_404(Post, pk=pk, is_published=True)
    related_posts = Post.objects.filter(
        post_category=post.post_category,
        is_published=True
    ).exclude(pk=pk)[:3]
    
    context = {
        'post': post,
        'related_posts': related_posts,
    }
    return render(request, 'blog/post_detail.html', context)


# ==================== AUTHENTICATION ====================

def user_login(request):
    """Login view"""
    if request.user.is_authenticated:
        return redirect('blog:dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('blog:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    
    return render(request, 'registration/login.html', {'form': form})


@login_required
def user_logout(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('blog:index')


# ==================== DASHBOARD ====================

@login_required
def dashboard(request):
    """Main dashboard showing all posts for management"""
    posts = Post.objects.all().select_related('post_category', 'author')
    categories = Categories.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        posts = posts.filter(
            Q(post_title__icontains=search_query) |
            Q(post_short__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'total_posts': Post.objects.count(),
        'published_posts': Post.objects.filter(is_published=True).count(),
        'draft_posts': Post.objects.filter(is_published=False).count(),
        'total_categories': categories.count(),
        'search_query': search_query,
    }
    return render(request, 'blog/dashboard.html', context)


# ==================== POST CRUD ====================

@login_required
def post_create(request):
    """Create new post"""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('blog:dashboard')
    else:
        form = PostForm()
    
    return render(request, 'blog/post_form.html', {
        'form': form,
        'action': 'Create',
    })


@login_required
def post_edit(request, pk):
    """Edit existing post"""
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully!')
            return redirect('blog:dashboard')
    else:
        form = PostForm(instance=post)
    
    return render(request, 'blog/post_form.html', {
        'form': form,
        'post': post,
        'action': 'Edit',
    })


@login_required
def post_delete(request, pk):
    """Delete post"""
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == 'POST':
        post_title = post.post_title
        post.delete()
        messages.success(request, f'Post "{post_title}" deleted successfully!')
        return redirect('blog:dashboard')
    
    return render(request, 'blog/post_confirm_delete.html', {'post': post})


# ==================== CATEGORY CRUD ====================

@login_required
def category_list(request):
    """List all categories"""
    categories = Categories.objects.all()
    
    context = {
        'categories': categories,
    }
    return render(request, 'blog/category_list.html', context)


@login_required
def category_create(request):
    """Create new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('blog:category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'blog/category_form.html', {
        'form': form,
        'action': 'Create',
    })


@login_required
def category_edit(request, pk):
    """Edit category"""
    category = get_object_or_404(Categories, pk=pk)
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('blog:category_list')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, 'blog/category_form.html', {
        'form': form,
        'category': category,
        'action': 'Edit',
    })


@login_required
def category_delete(request, pk):
    """Delete category"""
    category = get_object_or_404(Categories, pk=pk)
    
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('blog:category_list')
    
    return render(request, 'blog/category_confirm_delete.html', {'category': category})
