import re

# Read the current views.py file
with open('/opt/project/tours/backend/tourism/views.py', 'r') as f:
    content = f.read()

# Add the imports
imports = [
    "from rest_framework.generics import (",
    "    ListAPIView, RetrieveAPIView, CreateAPIView, ListCreateAPIView,",
    "    RetrieveUpdateAPIView, RetrieveUpdateDestroyAPIView,",
    ")",
    "from rest_framework import filters",
    "from rest_framework.decorators import api_view",
    "from rest_framework.response import Response",
    "from django_filters.rest_framework import DjangoFilterBackend",
    "from django.db.models import Q",
    "from django.utils import timezone",
]

# Split the content at the first import
parts = content.split("from", 1)
if len(parts) == 2:
    # Add our imports at the start and reconstruct the file
    new_content = parts[0] + "\n".join(imports) + "\nfrom" + parts[1]

    # Replace any generics.XXXAPIView occurrences with just XXXAPIView
    patterns = [
        (r'generics\.ListAPIView', 'ListAPIView'),
        (r'generics\.RetrieveAPIView', 'RetrieveAPIView'),
        (r'generics\.CreateAPIView', 'CreateAPIView'),
        (r'generics\.ListCreateAPIView', 'ListCreateAPIView'),
        (r'generics\.RetrieveUpdateAPIView', 'RetrieveUpdateAPIView'),
        (r'generics\.RetrieveUpdateDestroyAPIView', 'RetrieveUpdateDestroyAPIView'),
    ]
    for pattern, replacement in patterns:
        new_content = re.sub(pattern, replacement, new_content)

    # Write the updated content back to the file
    with open('/opt/project/tours/backend/tourism/views.py', 'w') as f:
        f.write(new_content)

print("Updated views.py imports and class definitions successfully")
