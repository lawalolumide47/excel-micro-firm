from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services_page, name="services"),
    path("how-it-works/", views.how_it_works, name="how_it_works"),
    path("impact/", views.impact, name="impact"),
    path("contact/", views.contact, name="contact"),
]