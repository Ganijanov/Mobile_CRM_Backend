from django.db import models

class Store(models.Model):
    name = models.CharField(max_length=50)
    

class WorkShift(models.Model):
    name = models.CharField(max_length=50)
    start_time = models.TimeField()
    end_time = models.TimeField()
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='work_shifts')

    def __str__(self):
        return f"{self.name} ({self.start_time} - {self.end_time}) at {self.store.name}"