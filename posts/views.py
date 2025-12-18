from django.db.models import Q 
from .models import Category, Post, Author, Tag
from django.shortcuts import render, get_object_or_404


def get_author(user):
    """Helper function to get author from user"""
    qs = Author.objects.filter(user=user)
    if qs.exists():
        return qs[0]
    return None


def homepage(request):
    """Homepage with featured posts and categories"""
    categories = Category.objects.all()[0:3]
    featured = Post.objects.filter(featured=True)
    latest = Post.objects.order_by('-timestamp')[0:3]
    context = {
        'object_list': featured,
        'latest': latest,
        'categories': categories,
    }
    return render(request, 'homepage.html', context)


def post(request, slug):
    """Single post detail view by slug"""
    post_obj = get_object_or_404(Post, slug=slug)
    latest = Post.objects.order_by('-timestamp')[:3]
    context = {
        'post': post_obj,
        'latest': latest,
    }
    return render(request, 'post.html', context)


def post_detail(request, pk):
    """Single post detail view by pk (for compatibility)"""
    post_obj = get_object_or_404(Post, pk=pk)
    latest = Post.objects.order_by('-timestamp')[:3]
    context = {
        'post': post_obj,
        'latest': latest,
    }
    return render(request, 'post.html', context)


def postlist(request, slug):
    """Posts filtered by category"""
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(categories__in=[category])
    context = {
        'posts': posts,
        'category': category,
    }
    return render(request, 'post_list.html', context)


def allposts(request):
    """All posts list"""
    posts = Post.objects.order_by('-timestamp')
    context = {
        'posts': posts,
    }
    return render(request, 'all_posts.html', context)


def tags_list(request):
    """All tags list"""
    tags = Tag.objects.all()
    context = {
        'tags': tags
    }
    return render(request, 'tags_list.html', context)


def about(request):
    """About page"""
    return render(request, 'about_page.html')


def search(request):
    """Search posts by title or overview"""
    queryset = Post.objects.all()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query) |
            Q(overview__icontains=query)
        ).distinct()
    context = {
        'object_list': queryset
    }
    return render(request, 'search_bar.html', context)


# Aliases for compatibility
post_list = postlist
