from django.contrib import admin
from django.utils.html import format_html
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    readonly_fields = ("subtotal",)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "colored_status", "total", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("user__username", "id")
    inlines = [OrderItemInline]
    readonly_fields = ("total", "created_at")

    actions = ["cancel_orders"]

    def cancel_orders(self, request, queryset):
        updated = queryset.update(status="canceled")
        self.message_user(request, f"{updated} order(s) were canceled.")
    cancel_orders.short_description = "Cancel selected orders"

    
    def has_delete_permission(self, request, obj=None):
        return False

    def colored_status(self, obj):
        if obj.status == "canceled":
            return format_html('<span style="color: red; font-weight: bold;">{}</span>', obj.get_status_display())
        return obj.get_status_display()
    colored_status.short_description = "Status"
