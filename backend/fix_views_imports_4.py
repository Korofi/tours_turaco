import re

# Read the current views.py file
with open('/opt/project/tours/backend/tourism/views.py', 'r') as f:
    content = f.read()

# Replace generics.ListAPIView with ListAPIView
content = content.replace('generics.ListAPIView', 'ListAPIView')
content = content.replace('generics.RetrieveAPIView', 'RetrieveAPIView')

# Update the rest_framework imports
old_import = "from rest_framework import generics, filters"
new_import = "from rest_framework import filters\nfrom rest_framework.generics import ListAPIView, RetrieveAPIView"
content = content.replace(old_import, new_import)

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/views.py', 'w') as f:
    f.write(content)

print("Updated views.py imports and class definitions successfully")
