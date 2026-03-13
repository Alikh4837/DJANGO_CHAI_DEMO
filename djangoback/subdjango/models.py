from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class chaivariety(models.Model):
    CHAI_TYPE_CHOICES = [
        ('ML', 'Masala Chai'),
        ('GR', 'Ginger Chai'),
        ('C', 'Cardamom Chai'),
        ('T', 'Tulsi Chai'),
        ('L', 'Lemon Chai'),
    ]
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='images/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=2, choices=CHAI_TYPE_CHOICES)
    description=models.TextField(default='')

    def __str__(self):
        return self.name
    
# ONE to MANY
class ChaiREview(models.Model):
    chai=models.ForeignKey(chaivariety,on_delete=models.CASCADE,related_name='reviews')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    rating =models.IntegerField()
    comment=models.TextField()
    date_added=models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f"{self.user.username} review for {self.chai.name}"
    
#Many to Many
class Store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=200)
    chaivarities=models.ManyToManyField(chaivariety, related_name='stores')
    def __str__(self):
        return self.name
    
#One to one
class ChaiCertificiate(models.Model):
    chai=models.OneToOneField(chaivariety,on_delete=models.CASCADE,related_name='certificate')
    certificate_number=models.CharField(max_length=100)
    issue_date=models.DateTimeField()
    expiry_date=models.DateTimeField()
    def __str__(self):
        return f"Certificate for {self.chai.name}"