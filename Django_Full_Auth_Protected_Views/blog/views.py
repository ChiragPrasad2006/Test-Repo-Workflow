from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def post_list(request):
    if request.user.is_authenticated:
        posts = Post.objects.filter(
            Q(status="published") | Q(author=request.user, status="draft")
        )
    else:
        posts = Post.objects.filter(status="published")

    return render(request, "blog/post_list.html", {"posts": posts})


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
