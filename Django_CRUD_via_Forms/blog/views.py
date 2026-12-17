from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def post_list(request):
    posts = Post.objects.all()
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/post_detail.html", {"post": post})


def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)

        if form.is_valid():
            post = form.save()
            return redirect(post.get_absolute_url())
    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form})


def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = PostForm(
        request.POST or None,
        request.FILES or None,
        instance=post,
    )

    if form.is_valid():
        post = form.save()
        return redirect(post.get_absolute_url())

    return render(request, "blog/post_form.html", {"form": form})


def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        post.delete()
        return redirect("post_list")

    return render(
        request,
        "blog/post_confirm_delete.html",
        {"post": post},
    )
