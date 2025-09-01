from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Category
from .forms import PostForm, CustomUserCreationForm, EmailAuthenticationForm
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.core.paginator import Paginator

def home(request):
    """Home/Landing page view"""
    # Get latest 3 posts for the landing page
    recent_posts = Post.objects.all().order_by('-created_at')[:3]
    total_posts = Post.objects.count()
    total_categories = Category.objects.count()
    return render(request, 'blog/home.html', {
        'recent_posts': recent_posts,
        'total_posts': total_posts,
        'total_categories': total_categories
    })

def post_list(request):
    posts_list = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts_list, 6)  # Show 6 posts per page
    page_number = request.GET.get('page')
    posts = paginator.get_page(page_number)
    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # Get related posts (same category, excluding current post)
    related_posts = Post.objects.filter(
        category=post.category
    ).exclude(pk=post.pk).order_by('-created_at')[:4]
    
    # If no related posts in same category, get latest posts
    if not related_posts.exists():
        related_posts = Post.objects.exclude(pk=post.pk).order_by('-created_at')[:4]
    
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'related_posts': related_posts
    })

@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            # set the authenticated user as the author
            post.author = request.user
            post.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'redirect_url': f'/post/{post.pk}/'})
            return redirect('post_detail', pk=post.pk)
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form})

@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # only the author or staff/superuser can edit
    if post.author and request.user != post.author and not request.user.is_staff:
        return HttpResponseForbidden("You are not allowed to edit this post.")

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            # ensure author remains unchanged (or set if it was None)
            if post.author is None:
                post.author = request.user
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form})


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    
    # Only the author or staff/superuser can delete
    if post.author and request.user != post.author and not request.user.is_staff:
        return HttpResponseForbidden("You are not allowed to delete this post.")

    if request.method == "POST":
        post_title = post.title  # Store title for success message
        post.delete()
        messages.success(request, f'Post "{post_title}" has been deleted successfully.')
        return redirect('post_list')
    
    return render(request, 'blog/post_confirm_delete.html', {'post': post})


@require_POST
def toggle_theme(request):
    theme = request.POST.get('theme', 'light')
    request.session['theme'] = theme
    return JsonResponse({'status': 'success', 'theme': theme})






@csrf_protect
def signup_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')  # or wherever you want to redirect authenticated users
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Automatically log in the user after registration
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')  # redirect to dashboard or home page
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'blog/signup.html', {'form': form})


@csrf_protect
def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')  # or wherever you want to redirect authenticated users
    
    if request.method == 'POST':
        form = EmailAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=email, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.get_full_name() or user.email}!')
                # Redirect to next page if specified, otherwise to dashboard
                next_page = request.GET.get('next', 'dashboard')
                return redirect(next_page)
        else:
            messages.error(request, 'Invalid email or password.')
    else:
        form = EmailAuthenticationForm()
    
    return render(request, 'blog/login.html', {'form': form})


def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@login_required
def dashboard_view(request):
    """Dashboard view for authenticated users"""
    return render(request, 'blog/dashboard.html', {
        'user': request.user
    })


@login_required
def profile_view(request):
    """User profile view"""
    return render(request, 'blog/profile.html', {
        'user': request.user
    })


def categories_api(request):
    """API endpoint to get all categories"""
    categories = Category.objects.all().values('id', 'name')
    return JsonResponse(list(categories), safe=False)