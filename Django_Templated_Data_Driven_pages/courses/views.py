from django.shortcuts import get_object_or_404, render

from .models import Course


def course_list(request):
    courses = Course.objects.select_related("category").all()
    return render(request, "courses/course_list.html", {"courses": courses})


def course_detail(request, course_id):
    course = get_object_or_404(
        Course.objects.select_related("category", "progress").prefetch_related(
            "modules",
            "prerequisites",
        ),
        pk=course_id,
    )
    return render(request, "courses/course_detail.html", {"course": course})
