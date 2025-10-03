from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.apps import apps

@receiver(post_migrate)
def create_roles(sender, **kwargs):
    if sender.name == "users":  # only run once for this app
        # Create Manager & Customer groups if not exist
        manager_group, _ = Group.objects.get_or_create(name="Manager")
        customer_group, _ = Group.objects.get_or_create(name="Customer")

        # Attach permissions to Manager
        product_model = apps.get_model("products", "Product")
        order_model = apps.get_model("orders", "Order")

        product_ct = apps.get_model("contenttypes", "ContentType").objects.get_for_model(product_model)
        order_ct = apps.get_model("contenttypes", "ContentType").objects.get_for_model(order_model)

        product_perms = Permission.objects.filter(content_type=product_ct)
        order_perms = Permission.objects.filter(content_type=order_ct)

        manager_group.permissions.set(list(product_perms) + list(order_perms))

        # Customer group gets no backend perms (handled by app logic)
