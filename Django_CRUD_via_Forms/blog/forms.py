from django import forms

from .models import Post, Tag


class PostForm(forms.ModelForm):
    tags_text = forms.CharField(
        required=False,
        label="Tags",
        widget=forms.TextInput(attrs={"placeholder": "python, django"}),
    )

    class Meta:
        model = Post
        fields = [
            "author",
            "category",
            "tags_text",
            "title",
            "slug",
            "content",
            "status",
            "image",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:
            tag_names = self.instance.tags.values_list("name", flat=True)
            self.fields["tags_text"].initial = ", ".join(tag_names)

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        placeholder_titles = ["test", "untitled", "placeholder"]

        if len(title) < 5:
            raise forms.ValidationError(
                "The title must have at least five characters."
            )

        if title.casefold() in placeholder_titles:
            raise forms.ValidationError("Choose a more descriptive title.")

        return title

    def clean_tags_text(self):
        tag_names = self.cleaned_data["tags_text"].split(",")
        cleaned_names = []

        for name in tag_names:
            name = name.strip()

            if not name:
                continue

            if len(name) > 50:
                raise forms.ValidationError(
                    "Each tag must be 50 characters or fewer."
                )

            cleaned_names.append(name)

        return ", ".join(cleaned_names)

    def clean_image(self):
        image = self.cleaned_data.get("image")

        if image and image.size > 2 * 1024 * 1024:
            raise forms.ValidationError("The image must be 2 MB or smaller.")

        return image

    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get("status")
        content = cleaned_data.get("content", "").strip()

        if status == "published" and len(content) < 50:
            raise forms.ValidationError(
                "Published posts need at least 50 characters of content."
            )

        return cleaned_data

    def save(self, commit=True):
        post = super().save(commit=commit)

        if commit:
            self.save_tags()
        else:
            self.save_m2m = self.save_tags

        return post

    def save_tags(self):
        tag_names = self.cleaned_data["tags_text"].split(",")
        tags = []

        for name in tag_names:
            name = name.strip()

            if name:
                tag, _ = Tag.objects.get_or_create(name=name)
                tags.append(tag)

        self.instance.tags.set(tags)
