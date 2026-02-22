from django.db import models

# Create your models here.
class Personnel(models.Model):
    personnel_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    military_rank = models.CharField(max_length=50)
    branch = models.CharField(max_length=50)
    date_of_joining = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class Unit(models.Model):
    unit_id = models.AutoField(primary_key=True)
    unit_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    command_type = models.CharField(max_length=50)

    def __str__(self):
        return self.unit_name

class Posting(models.Model):
    posting_id = models.AutoField(primary_key=True)
    personnel = models.ForeignKey(
        Personnel,
        on_delete=models.CASCADE
    )
    unit = models.ForeignKey(
        Unit,
        on_delete=models.CASCADE
    )
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.personnel.name} - {self.unit.unit_name}"