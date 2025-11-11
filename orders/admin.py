from django.contrib import admin
from .models import TopupOrder

@admin.register(TopupOrder)
class TopupOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "game_uid", "amount", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("game_uid", "payment_utr")
    readonly_fields = ("created_at",)
