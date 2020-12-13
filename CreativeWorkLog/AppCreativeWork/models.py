from django.db import models
#from django.contrib.auth.models import User

class Employee(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.first_name

class Technical(models.Model):
    MONTH = (
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
        (6, 6),
        (7, 7),
        (8, 8),
        (9, 9),
        (10, 10),
        (11, 11),
        (12, 12),
    )
    YEAR = (
        (2020, 2020),
        (2021, 2021),
        (2022, 2022),
        (2023, 2023),
        (2024, 2024),
        (2025, 2025),
        (2026, 2026),
        (2027, 2027),
        (2028, 2028),
        (2029, 2029),
        (2030, 2030),
    )
    year = models.IntegerField(default=0, null=True, choices=YEAR)
    month = models.IntegerField(default=0, null=True, choices=MONTH)
    working_hours = models.IntegerField(default=0)

    def __str__(self):
        return str(self.month)


class Log(models.Model):
    employee = models.ForeignKey(Employee, null=True, on_delete=models.SET_NULL)
    tech = models.ForeignKey(Technical, null=True, on_delete=models.SET_NULL)
    date_log = models.DateField()
    vacations_hours = models.FloatField(default=0)
    creative_hours = models.FloatField(default=0)
    link_vcs = models.CharField(max_length=1000)

    def __str__(self):
        return str(self.creative_hours)








