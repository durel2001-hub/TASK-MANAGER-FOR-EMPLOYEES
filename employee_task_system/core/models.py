from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

STATUS_CHOICES = [
    ('Not Started', 'Not Started'),
    ('Ongoing', 'Ongoing'),
    ('Completed', 'Completed'),
]

class Task(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Not Started')
    approved = models.BooleanField(default=False)

    def __str__(self):
        return self.title
