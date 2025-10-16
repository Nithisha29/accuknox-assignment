import os
import django
import time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_signals_project.settings')
django.setup()

from core.models import Student
from core.rectangle import Rectangle

print("---- Testing Django Signals ----")
start = time.time()
Student.objects.create(name="Alice")
end = time.time()
print(f"Time taken: {end - start} seconds")

print("\n---- Testing Rectangle Class ----")
rect = Rectangle(10, 5)
for dim in rect:
    print(dim)
