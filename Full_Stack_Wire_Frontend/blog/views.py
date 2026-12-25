from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import ensure_csrf_cookie
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import permissions, viewsets
from rest_framework.filters import OrderingFilter, SearchFilter

from .forms import PostForm
from .models import Category, Post, Tag
from .permissions import IsAuthorOrReadOnly
from .serializers import CategorySerializer, PostSerializer, TagSerializer


def post_list(request):
    search_query = request.GET.get("q", "").strip()
    visible_posts = Q(status="published")

    if request.user.is_authenticated:
        visible_posts |= Q(author=request.user, status="draft")

    posts = Post.objects.filter(visible_posts)

    if search_query:
        posts = posts.filter(
            Q(title__icontains=search_query)
            | Q(content__icontains=search_query)
        )

    posts = posts.select_related("author", "category").prefetch_related("tags")
    visible_category_posts = Q(posts__status="published")

    if request.user.is_authenticated:
        visible_category_posts |= Q(
            posts__author=request.user,
            posts__status="draft",
        )

    categories = Category.objects.annotate(
        post_count=Count("posts", filter=visible_category_posts)
    ).order_by("name")
    post_summary = Post.objects.filter(visible_posts).aggregate(
        total_posts=Count("id"),
        published_posts=Count("id", filter=Q(status="published")),
    )

    context = {
        "posts": posts,
        "categories": categories,
        "post_summary": post_summary,
        "search_query": search_query,
    }

    return render(request, "blog/post_list.html", context)


def post_detail(request, slug):
    if request.user.is_authenticated:
        posts = Post.objects.filter(
            Q(status="published") | Q(author=request.user, status="draft")
        )
        post = get_object_or_404(posts, slug=slug)
    else:
        post = get_object_or_404(Post, slug=slug, status="published")

    return render(request, "blog/post_detail.html", {"post": post})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("post_list")
    else:
        form = UserCreationForm()

    return render(request, "blog/register.html", {"form": form})


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            return redirect(post.get_absolute_url())
    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    form = PostForm(
        request.POST or None,
        request.FILES or None,
        instance=post,
    )

    if form.is_valid():
        post = form.save()
        return redirect(post.get_absolute_url())

    return render(request, "blog/post_form.html", {"form": form})


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("post_list")

    return render(
        request,
        "blog/post_confirm_delete.html",
        {"post": post},
    )


@ensure_csrf_cookie
def posts_app(request):
    return render(request, "blog/posts_app.html")


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        IsAuthorOrReadOnly,
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]
    filterset_fields = ["status", "category", "tags", "author__username"]
    search_fields = ["title", "content", "category__name", "tags__name"]
    ordering_fields = ["created_at", "updated_at", "title"]
    ordering = ["-created_at"]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            posts = self.queryset.filter(
                Q(status="published")
                | Q(author=self.request.user)
            )
        else:
            posts = self.queryset.filter(status="published")

        return posts.select_related(
            "author",
            "category",
        ).prefetch_related("tags").distinct()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all().order_by("name")
    serializer_class = TagSerializer
