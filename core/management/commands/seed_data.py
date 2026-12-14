from django.core.management.base import BaseCommand
from core.models import SiteSettings, Service


class Command(BaseCommand):
    help = "Seed initial site data (settings + services)"

    def handle(self, *args, **kwargs):
        s, created = SiteSettings.objects.get_or_create(pk=1)
        self.stdout.write(self.style.SUCCESS(
            "SiteSettings " + ("created" if created else "already exists")))

        services = [
            {"title": "Small Loans", "order": 1, "icon": "💰",
             "description": "Accessible small-scale credit to help eligible individuals "
                            "and micro-enterprises address financial needs, support "
                            "business activities and create opportunities for growth."},
            {"title": "Savings Services", "order": 2, "icon": "🏦",
             "description": "We promote regular savings habits and financial discipline "
                            "to help individuals build financial security and prepare "
                            "for future needs."},
            {"title": "Insurance Solutions", "order": 3, "icon": "🛡️",
             "description": "Supporting access to insurance solutions that help "
                            "individuals and businesses manage financial risks and "
                            "unexpected circumstances."},
            {"title": "Working Capital Support", "order": 4, "icon": "📈",
             "description": "Financial opportunities to help small businesses manage "
                            "daily operations, improve business activities and pursue "
                            "growth."},
            {"title": "Payment Services", "order": 5, "icon": "💳",
             "description": "Improving access to convenient financial transactions and "
                            "payment solutions for individuals and businesses."},
            {"title": "Financial Literacy", "order": 6, "icon": "📚",
             "description": "Promoting awareness of savings, budgeting, credit "
                            "management and sound financial practices for responsible "
                            "financial decisions."},
        ]
        for svc in services:
            obj, created = Service.objects.get_or_create(
                title=svc["title"], defaults=svc)
            if created:
                self.stdout.write(self.style.SUCCESS(f"Added service: {svc['title']}"))

        self.stdout.write(self.style.SUCCESS("Seed complete."))