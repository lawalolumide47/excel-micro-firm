from django.db import models


class SiteSettings(models.Model):
    company_name = models.CharField(max_length=120, default="Excel Micro Firm Limited")
    email = models.EmailField(default="excelmicrofirmlimited@gmail.com")
    phone = models.CharField(max_length=40, blank=True)
    whatsapp = models.CharField(
        max_length=40, blank=True,
        help_text="Digits only, e.g. 2348012345678",
    )
    address = models.TextField(
        default="No. 19 Calabar Lane, Obudu Town, Obudu LGA, Cross River State, Nigeria.")
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    class Meta:
        verbose_name = "Site settings"
        verbose_name_plural = "Site settings"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        return cls.objects.get_or_create(pk=1)[0]

    def __str__(self):
        return "Site settings"


class ContentBlock(models.Model):
    key = models.SlugField(max_length=120, unique=True)
    value = models.TextField(blank=True)

    def __str__(self):
        return self.key


class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=60, blank=True, help_text="Emoji or short label")
    order = models.PositiveIntegerField(default=0)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    CATEGORIES = [
        ("community", "Community Activities"),
        ("business", "Small Business Development"),
        ("women", "Women Empowerment"),
        ("entrepreneurship", "Entrepreneurship"),
        ("education", "Financial Education"),
        ("company", "Company Activities"),
    ]
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=200, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORIES, default="community")
    order = models.PositiveIntegerField(default=0)
    published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.caption or f"Image #{self.pk}"


class SuccessStory(models.Model):
    name = models.CharField(max_length=120, help_text="Name or approved display identity")
    background = models.CharField(max_length=200, blank=True)
    story = models.TextField()
    impact = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to="stories/", blank=True, null=True)
    published = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]
        verbose_name_plural = "Success stories"

    def __str__(self):
        return self.name


class Enquiry(models.Model):
    CATEGORIES = [
        ("general", "General Enquiry"),
        ("loans", "Small Loans"),
        ("savings", "Savings Services"),
        ("insurance", "Insurance Solutions"),
        ("capital", "Working Capital Support"),
        ("partnership", "Partnership Opportunities"),
        ("investment", "Investment Enquiries"),
        ("other", "Other"),
    ]
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    category = models.CharField(max_length=40, choices=CATEGORIES, default="general")
    message = models.TextField()
    consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Enquiries"

    def __str__(self):
        return f"{self.name} — {self.get_category_display()}"