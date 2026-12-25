const app = document.getElementById("posts-app");
const isAuthenticated = app.dataset.authenticated === "true";
const currentUsername = app.dataset.username || "";

const statusMessage = document.getElementById("status-message");
const postList = document.getElementById("post-list");
const prevBtn = document.getElementById("prev-btn");
const nextBtn = document.getElementById("next-btn");
const postForm = document.getElementById("post-form");
const submitBtn = document.getElementById("submit-btn");
const titleInput = document.getElementById("title");
const slugInput = document.getElementById("slug");
const categorySelect = document.getElementById("category");
const tagList = document.getElementById("tag-list");
const searchInput = document.getElementById("search-input");
const statusFilter = document.getElementById("status-filter");
const filterBtn = document.getElementById("filter-btn");

let currentPageUrl = "/api/posts/";
let prevUrl = null;
let nextUrl = null;

function getCookie(name) {
    const match = document.cookie.match(new RegExp(`(^|;\\s*)${name}=([^;]+)`));
    return match ? decodeURIComponent(match[2]) : null;
}

function getCsrfToken() {
    return (
        getCookie("csrftoken") ||
        document.querySelector("[name=csrfmiddlewaretoken]")?.value ||
        ""
    );
}

function showMessage(text, type = "") {
    statusMessage.textContent = text;
    statusMessage.className = type ? `status-banner ${type}` : "status-banner";
}

function formatErrors(errData) {
    if (!errData) {
        return "Request failed.";
    }
    if (errData.detail) {
        return errData.detail;
    }
    return Object.entries(errData)
        .map(([field, messages]) => {
            const text = Array.isArray(messages) ? messages.join(" ") : String(messages);
            return `${field}: ${text}`;
        })
        .join(" | ");
}

function slugify(value) {
    return value
        .toLowerCase()
        .trim()
        .replace(/[^a-z0-9\s-]/g, "")
        .replace(/\s+/g, "-")
        .replace(/-+/g, "-");
}

function buildFilteredUrl() {
    const params = new URLSearchParams();
    const search = searchInput.value.trim();
    const status = statusFilter.value;

    if (search) {
        params.set("search", search);
    }
    if (status) {
        params.set("status", status);
    }

    const query = params.toString();
    return query ? `/api/posts/?${query}` : "/api/posts/";
}

async function loadOptions() {
    if (!categorySelect || !tagList) {
        return;
    }

    try {
        const [catRes, tagRes] = await Promise.all([
            fetch("/api/categories/", { credentials: "same-origin" }),
            fetch("/api/tags/", { credentials: "same-origin" }),
        ]);

        if (catRes.ok) {
            const catData = await catRes.json();
            const categories = Array.isArray(catData) ? catData : catData.results || [];
            categories.forEach((cat) => {
                const option = document.createElement("option");
                option.value = cat.id;
                option.textContent = cat.name;
                categorySelect.appendChild(option);
            });
        }

        if (tagRes.ok) {
            const tagData = await tagRes.json();
            const tags = Array.isArray(tagData) ? tagData : tagData.results || [];
            tags.forEach((tag) => {
                const label = document.createElement("label");
                const checkbox = document.createElement("input");
                checkbox.type = "checkbox";
                checkbox.name = "tags";
                checkbox.value = tag.id;
                label.appendChild(checkbox);
                label.appendChild(document.createTextNode(tag.name));
                tagList.appendChild(label);
            });
        }
    } catch (err) {
        showMessage("Could not load categories or tags.", "error");
    }
}

function renderPosts(posts) {
    postList.innerHTML = "";

    if (posts.length === 0) {
        const empty = document.createElement("p");
        empty.textContent = "No posts found.";
        postList.appendChild(empty);
        return;
    }

    posts.forEach((post) => {
        const article = document.createElement("article");
        article.dataset.id = post.id;

        const header = document.createElement("div");
        header.className = "post-header";

        const headingGroup = document.createElement("div");

        const title = document.createElement("h3");
        title.textContent = post.title;
        headingGroup.appendChild(title);

        const meta = document.createElement("p");
        meta.className = "meta";
        meta.textContent = `By ${post.author} - ${post.status}`;
        headingGroup.appendChild(meta);

        header.appendChild(headingGroup);

        if (isAuthenticated && post.author === currentUsername) {
            const deleteBtn = document.createElement("button");
            deleteBtn.type = "button";
            deleteBtn.textContent = "Delete";
            deleteBtn.className = "delete-btn";
            deleteBtn.dataset.id = post.id;
            header.appendChild(deleteBtn);
        }

        article.appendChild(header);

        const content = document.createElement("p");
        content.className = "post-content";
        content.textContent = post.content;
        article.appendChild(content);

        postList.appendChild(article);
    });
}

async function loadPosts(url = "/api/posts/") {
    currentPageUrl = url;
    prevBtn.disabled = true;
    nextBtn.disabled = true;
    showMessage("Loading posts...");

    try {
        const response = await fetch(url, { credentials: "same-origin" });

        if (!response.ok) {
            const errData = await response.json().catch(() => null);
            showMessage(formatErrors(errData), "error");
            return;
        }

        const data = await response.json();
        const posts = Array.isArray(data) ? data : data.results || [];
        prevUrl = data.previous || null;
        nextUrl = data.next || null;

        renderPosts(posts);
        showMessage("");
    } catch (err) {
        showMessage("Failed to load posts.", "error");
    } finally {
        prevBtn.disabled = !prevUrl;
        nextBtn.disabled = !nextUrl;
    }
}

if (titleInput && slugInput) {
    titleInput.addEventListener("input", () => {
        if (!slugInput.dataset.edited) {
            slugInput.value = slugify(titleInput.value);
        }
    });

    slugInput.addEventListener("input", () => {
        slugInput.dataset.edited = slugInput.value ? "true" : "";
    });
}

if (postForm) {
    postForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const checkedTags = Array.from(
            postForm.querySelectorAll('input[name="tags"]:checked')
        ).map((el) => Number(el.value));

        const payload = {
            title: titleInput.value.trim(),
            slug: slugInput.value.trim(),
            content: document.getElementById("content").value.trim(),
            status: document.getElementById("status").value,
            category: categorySelect.value ? Number(categorySelect.value) : null,
            tags: checkedTags,
        };

        submitBtn.disabled = true;
        submitBtn.textContent = "Creating...";
        showMessage("Creating post...");

        try {
            const response = await fetch("/api/posts/", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": getCsrfToken(),
                },
                body: JSON.stringify(payload),
            });

            if (!response.ok) {
                const errData = await response.json().catch(() => null);
                showMessage(formatErrors(errData), "error");
                return;
            }

            postForm.reset();
            if (slugInput) {
                slugInput.dataset.edited = "";
            }
            await loadPosts(buildFilteredUrl());
            showMessage("Post created.", "success");
        } catch (err) {
            showMessage("Network error while creating post.", "error");
        } finally {
            submitBtn.disabled = false;
            submitBtn.textContent = "Create post";
        }
    });
}

postList.addEventListener("click", async (event) => {
    const button = event.target.closest(".delete-btn");
    if (!button) {
        return;
    }

    if (!confirm("Delete this post?")) {
        return;
    }

    const postId = button.dataset.id;
    button.disabled = true;
    button.textContent = "Deleting...";

    try {
        const response = await fetch(`/api/posts/${postId}/`, {
            method: "DELETE",
            credentials: "same-origin",
            headers: {
                "X-CSRFToken": getCsrfToken(),
            },
        });

        if (response.status === 204) {
            await loadPosts(currentPageUrl);
            showMessage("Post deleted.", "success");
            return;
        }

        const errData = await response.json().catch(() => null);
        showMessage(formatErrors(errData), "error");
        button.disabled = false;
        button.textContent = "Delete";
    } catch (err) {
        showMessage("Network error while deleting post.", "error");
        button.disabled = false;
        button.textContent = "Delete";
    }
});

prevBtn.addEventListener("click", () => {
    if (prevUrl) {
        loadPosts(prevUrl);
    }
});

nextBtn.addEventListener("click", () => {
    if (nextUrl) {
        loadPosts(nextUrl);
    }
});

filterBtn.addEventListener("click", () => {
    loadPosts(buildFilteredUrl());
});

loadOptions();
loadPosts();
