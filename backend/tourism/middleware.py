import re
from django.utils.deprecation import MiddlewareMixin

class AdminPathFixMiddleware(MiddlewareMixin):
    """
    Middleware to fix admin form action URLs to include the /tours prefix
    """
    def process_response(self, request, response):
        # Only process admin pages
        if request.path.startswith('/admin/') and response.status_code == 200:
            if hasattr(response, 'content') and response['Content-Type'].startswith('text/html'):
                content = response.content.decode('utf-8')
                
                # Fix admin login form action
                content = re.sub(
                    r'action="/admin/login/"',
                    'action="/tours/admin/login/"',
                    content
                )
                
                # Fix other admin form actions
                content = re.sub(
                    r'action="/admin/([^"]*)"',
                    r'action="/tours/admin/\1"',
                    content
                )
                
                # Fix admin URLs in JavaScript or other places
                content = re.sub(
                    r'"/admin/',
                    '"/tours/admin/',
                    content
                )
                
                response.content = content.encode('utf-8')
                response['Content-Length'] = len(response.content)
        
        return response
