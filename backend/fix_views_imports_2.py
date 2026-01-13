import re

# Read the current views.py file
with open('/opt/project/tours/backend/tourism/views.py', 'r') as f:
    content = f.read()

# Update the rest_framework import line
old_import = "from rest_framework import generics, filters"
new_import = "from rest_framework.generics import ListAPIView, RetrieveAPIView"
content = content.replace(old_import, new_import)

# Write the updated content back to the file
with open('/opt/project/tours/backend/tourism/views.py', 'w') as f:
    f.write(content)

print("Updated views.py imports successfully")
