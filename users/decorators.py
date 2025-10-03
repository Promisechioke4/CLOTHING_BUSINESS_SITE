from django.contrib.auth.decorators import user_passes_test

def manager_required(view_func):
    """Only Managers & Superusers allowed"""
    decorated_view_func = user_passes_test(
        lambda u: u.is_superuser or u.groups.filter(name="Manager").exists()
    )(view_func)
    return decorated_view_func

def customer_required(view_func):
    """Only Customers allowed"""
    decorated_view_func = user_passes_test(
        lambda u: u.groups.filter(name="Customer").exists()
    )(view_func)
    return decorated_view_func
