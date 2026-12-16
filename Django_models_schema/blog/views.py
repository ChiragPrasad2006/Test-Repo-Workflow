from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from .models import Post


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    page_text = post.title + "\n\n" + post.content
    return HttpResponse(page_text, content_type="text/plain")
