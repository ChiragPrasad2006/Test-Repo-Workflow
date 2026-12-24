from django.db import connection, reset_queries
from django.db.models import Count, Q

from .models import Category, Post


def show_query_examples(query="django"):
    published_posts = Post.objects.filter(status="published")
    non_draft_posts = Post.objects.exclude(status="draft")
    search_posts = Post.objects.filter(
        Q(status="published")
        & (
            Q(title__icontains=query)
            | Q(content__icontains=query)
        )
    )
    not_draft_posts = Post.objects.filter(~Q(status="draft"))
    post_summary = Post.objects.aggregate(
        total_posts=Count("id"),
        published_posts=Count("id", filter=Q(status="published")),
    )
    category_counts = Category.objects.annotate(post_count=Count("posts"))

    print("Published post titles:", list(published_posts.values_list("title", flat=True)))
    print("Posts excluding drafts:", list(non_draft_posts.values_list("title", flat=True)))
    print("Published posts matching the search:", list(search_posts.values_list("title", flat=True)))
    print("Posts matching Q NOT draft:", list(not_draft_posts.values_list("title", flat=True)))
    print("Post summary:", post_summary)
    print(
        "Category post counts:",
        list(category_counts.values_list("name", "post_count")),
    )


def show_related_query_counts():
    reset_queries()
    posts = list(Post.objects.all())

    for post in posts:
        _ = post.author.username

    before_count = len(connection.queries)
    reset_queries()
    optimized_posts = list(Post.objects.select_related("author", "category"))

    for post in optimized_posts:
        _ = post.author.username

    after_count = len(connection.queries)

    print("Queries before select_related:", before_count)
    print("Queries after select_related:", after_count)
    print("Number of posts checked:", len(optimized_posts))

    return before_count, after_count
