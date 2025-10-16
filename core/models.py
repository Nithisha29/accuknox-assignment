from django.db import models
import threading
import time
from django.db.models.signals import post_save
from django.dispatch import receiver

class Student(models.Model):
    name = models.CharField(max_length=100)

# ----- Django Signals -----
@receiver(post_save, sender=Student)
def my_signal(sender, instance, **kwargs):
    print("Signal started...")
    time.sleep(2)
    print("Signal finished...")
    print(f"Signal running in thread: {threading.current_thread().name}")

