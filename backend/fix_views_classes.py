import re

# Read the current views.py file
with open('/opt/project/tours/backend/tourism/views.py', 'r') as f:
    content = f.read()

# Replace generics.ListAPIView with ListAPIView
content = content.replace('generics.ListAPIView', 'ListAPIView')
content = content.replace('generics.RetrieveAPIView', 'RetrieveAPIView')

# Remove the generics import since we're now importing the classes directly
content = content.replace('from rest_framework import generics, filters', 'from rest_framework import filters')

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/views.py', 'w') as f:
    f.write(content)

print("Updated views.py class definitions successfully")
