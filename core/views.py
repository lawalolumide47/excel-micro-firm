from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, redirect

from .forms import ContactForm
from .models import SiteSettings, Service, GalleryImage, SuccessStory


def _ctx():
    return {"site": SiteSettings.load()}


def home(request):
    services = Service.objects.filter(published=True)[:6]
    return render(request, "core/home.html", {**_ctx(), "services": services})


def about(request):
    return render(request, "core/about.html", _ctx())


def services_page(request):
    services = Service.objects.filter(published=True)
    return render(request, "core/services.html", {**_ctx(), "services": services})


def how_it_works(request):
    return render(request, "core/how_it_works.html", _ctx())


def impact(request):
    images = GalleryImage.objects.filter(published=True)
    stories = SuccessStory.objects.filter(published=True)
    return render(request, "core/impact.html",
                  {**_ctx(), "images": images, "stories": stories})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            try:
                send_mail(
                    subject=f"New enquiry: {enquiry.get_category_display()}",
                    message=(
                        f"From: {enquiry.name} <{enquiry.email}>\n"
                        f"Phone: {enquiry.phone or '—'}\n"
                        f"Category: {enquiry.get_category_display()}\n\n"
                        f"{enquiry.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_NOTIFY_EMAIL],
                    fail_silently=True,
                )
            except Exception:
                pass
            messages.success(request, "Thank you — your enquiry has been received.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {**_ctx(), "form": form})