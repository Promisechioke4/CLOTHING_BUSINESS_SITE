from django.contrib.auth.decorators import user_passes_test

def staff_required(view_func):
    """
    Allow only staff or admin users.
    """
    return user_passes_test(
        lambda u: u.is_authenticated and (u.role == "staff" or u.role == "admin")
    )(view_func)


def admin_required(view_func):
    """
    Allow only admin users.
    """
    return user_passes_test(
        lambda u: u.is_authenticated and u.role == "admin"
    )(view_func)
