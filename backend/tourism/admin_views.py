from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt

@never_cache
@staff_member_required
@csrf_exempt  # Temporary fix for logout issues
def safe_logout(request):
    """
    Safe logout view that handles CSRF issues
    """
    logout(request)
    messages.success(request, "You have been successfully logged out.")
    return redirect('/admin/login/')
