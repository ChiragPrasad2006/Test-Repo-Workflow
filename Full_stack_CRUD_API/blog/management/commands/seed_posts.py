from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from blog.models import Category, Post


class Command(BaseCommand):
    help = "Create ten sample posts for API pagination."

    def handle(self, *args, **options):
        author = get_user_model().objects.order_by("id").first()

        if author is None:
            raise CommandError(
                "Create a user with createsuperuser before seeding posts."
            )

        category, _ = Category.objects.get_or_create(
            slug="api-examples",
            defaults={"name": "API Examples"},
        )
        posts_created = 0

        for number in range(1, 11):
            slug = f"pagination-example-{number}"
            post, created = Post.objects.get_or_create(
                slug=slug,
                defaults={
                    "author": author,
                    "category": category,
                    "title": f"Pagination example {number}",
                    "content": (
                        f"This is sample post number {number} for "
                        "demonstrating the blog API."
                    ),
                    "status": "published",
                },
            )

            if created:
                posts_created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Created {posts_created} posts for {author.username}."
            )
        )
