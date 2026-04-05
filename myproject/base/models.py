from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Profile(models.Model):
    ROLE_CHOICES=(
        ('viewer','Viewer'),
        ('analyst','Analyst'),
        ('admin','Admin'),
    )

    user=models.OneToOneField(User,on_delete=models.CASCADE)
    role=models.CharField(max_length=10,choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username}-{self.role}"

    
class Category(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class FinancialRecord(models.Model):
    TYPE_CHOICES=(
        ('income','Income'),
        ('expense','Expense'),
    )
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    type=models.CharField(max_length=10,choices=TYPE_CHOICES)
    category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    date=models.DateField()
    description=models.TextField(blank=True)
    created_by=models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.type}-{self.amount}"