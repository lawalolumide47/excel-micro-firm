import os

directories = [
    "emfl",
    "core/migrations",
    "core/management/commands",
    "core/templatetags",
    "core/templates/core",
    "static/css",
]

files = [
    "manage.py",
    ".env.example",
    ".gitignore",
    "README.md",
    "requirements.txt",
    "emfl/__init__.py",
    "emfl/asgi.py",
    "emfl/settings.py",
    "emfl/urls.py",
    "emfl/wsgi.py",
    "core/__init__.py",
    "core/admin.py",
    "core/apps.py",
    "core/forms.py",
    "core/models.py",
    "core/urls.py",
    "core/views.py",
    "core/migrations/__init__.py",
    "core/management/__init__.py",
    "core/management/commands/__init__.py",
    "core/management/commands/seed_data.py",
    "core/templatetags/__init__.py",
    "core/templatetags/content.py",
    "core/templates/core/base.html",
    "core/templates/core/home.html",
    "core/templates/core/about.html",
    "core/templates/core/services.html",
    "core/templates/core/how_it_works.html",
    "core/templates/core/impact.html",
    "core/templates/core/contact.html",
    "static/css/main.css",
]

for d in directories:
    os.makedirs(d, exist_ok=True)
    print(f"  dir:  {d}")

for f in files:
    if not os.path.exists(f):
        open(f, "w").close()
        print(f"  file: {f}")

print("\nAll folders and files created. Now paste the contents into each file.")