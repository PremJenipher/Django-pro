from django.db import models

class machine(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    images=models.ImageField(upload_to='image')
class construct(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    images = models.ImageField(upload_to='mech')

class machineOrder(models.Model):
    customer_name=models.CharField(max_length=100)
    customer_email=models.EmailField()
    product=models.ForeignKey(machine, on_delete=models.CASCADE)
    payment_method=models.CharField(max_length=50)
    status=models.CharField(max_length=20, default='Pending')
    created_at=models.DateTimeField(auto_now_add=True)

class constructOrder(models.Model):
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    product = models.ForeignKey(construct, on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=50)
    status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
  
    def __str__(self):
        return f"Order #{self.id} - {self.product.name}"
    



class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"
   
# Create your models here.
