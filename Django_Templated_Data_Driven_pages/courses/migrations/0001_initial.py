import django.db.models.deletion
from django.db import migrations, models


def add_example_courses(apps, schema_editor):
    Category = apps.get_model("courses", "Category")
    Course = apps.get_model("courses", "Course")
    Module = apps.get_model("courses", "Module")
    CourseProgress = apps.get_model("courses", "CourseProgress")

    category = Category.objects.create(name="Web Development")
    python_course = Course.objects.create(
        title="Python Foundations",
        summary="Learn Python basics, variables, conditions, loops, and functions.",
        difficulty="beginner",
        estimated_hours=6,
        category=category,
    )
    django_course = Course.objects.create(
        title="Django Web Basics",
        summary="Build simple pages with Django views, URL patterns, and templates.",
        difficulty="beginner",
        estimated_hours=8,
        category=category,
    )
    pages_course = Course.objects.create(
        title="Building Data-Driven Pages",
        summary="Organize reusable pages with template inheritance and dynamic data.",
        difficulty="intermediate",
        estimated_hours=5,
        category=category,
    )

    django_course.prerequisites.add(python_course)
    pages_course.prerequisites.add(python_course, django_course)

    modules = {
        python_course: [
            "Python values and variables",
            "Conditions and loops",
            "Functions and simple modules",
        ],
        django_course: [
            "Django projects and apps",
            "Views and URL patterns",
            "Templates and context data",
        ],
        pages_course: [
            "Base templates and blocks",
            "Template loops and conditions",
            "Filters and detail pages",
        ],
    }

    for course, titles in modules.items():
        for position, title in enumerate(titles, start=1):
            Module.objects.create(
                course=course,
                title=title,
                position=position,
            )

    CourseProgress.objects.create(course=python_course, status="completed")
    CourseProgress.objects.create(course=django_course, status="in_progress")
    CourseProgress.objects.create(course=pages_course, status="not_started")


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('name', models.CharField(max_length=100)),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Course',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('title', models.CharField(max_length=150)),
                ('summary', models.TextField()),
                ('difficulty', models.CharField(choices=[('beginner', 'Beginner'), ('intermediate', 'Intermediate')], max_length=20)),
                ('estimated_hours', models.PositiveIntegerField()),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='courses', to='courses.category')),
                ('prerequisites', models.ManyToManyField(blank=True, related_name='required_for', to='courses.course')),
            ],
            options={
                'db_table': 'learning_course',
                'ordering': ['title'],
            },
        ),
        migrations.CreateModel(
            name='FeaturedCourse',
            fields=[
            ],
            options={
                'ordering': ['title'],
                'proxy': True,
                'indexes': [],
                'constraints': [],
            },
            bases=('courses.course',),
        ),
        migrations.CreateModel(
            name='CourseProgress',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('status', models.CharField(choices=[('not_started', 'Not started'), ('in_progress', 'In progress'), ('completed', 'Completed')], default='not_started', max_length=20)),
                ('course', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='progress', to='courses.course')),
            ],
        ),
        migrations.CreateModel(
            name='Module',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('title', models.CharField(max_length=150)),
                ('position', models.PositiveIntegerField()),
                ('course', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='modules', to='courses.course')),
            ],
            options={
                'ordering': ['position'],
            },
        ),
        migrations.RunPython(add_example_courses, migrations.RunPython.noop),
    ]
