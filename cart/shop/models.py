from django.db import models
from django.contrib.auth.models import User
import datetime
import os
from django import forms




def getFileName(request,filename):
    now_time=datetime.datetime.now().strftime("%Y%m%D%H:%M:%S")
    new_filename="%s%s"%(now_time,filename)
    return os.path.join('uploads/',new_filename)

# Create your models here.



class Category(models.Model):
    name=models.CharField(max_length=100,null=False,blank=False)
    image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    discription=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    
    def __str__(self) :
        return self.name
    


class Product(models.Model):
    Category=models.ForeignKey(Category,on_delete=models.CASCADE)
    name=models.CharField(max_length=100,null=False,blank=False)
    created_at = models.DateTimeField(auto_now_add=True)  # ✅ auto set when created
    updated_at = models.DateTimeField(auto_now=True) 
    vendor=models.CharField(max_length=100,null=False,blank=False)
    product_image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    quantity=models.IntegerField(null=False,blank=False)
    original_price=models.FloatField(null=False,blank=False)
    selling_price=models.FloatField(null=False,blank=False)
    discription=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    trending=models.BooleanField(default=False,help_text="0-default,1-Trending")
   
    
    
    # product_image = models.ImageField(upload_to='products/')


    def __str__(self) :
        return self.name
    
class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_qty = models.IntegerField(null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 
    date_added = models.DateTimeField(auto_now_add=True)
    
    @property
    def total_cost(self):
        return self.product_qty * self.product.selling_price

    def __str__(self):
        return f"{self.user.username}'s cart - {self.product.name} (Qty: {self.product_qty})"






class Out(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
   


from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Order(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_ACCEPTED = 'accepted'
    STATUS_REJECTED = 'rejected'
    STATUS_CHOICES = (
        (STATUS_PENDING, 'Pending'),
        (STATUS_ACCEPTED, 'Accepted'),
        (STATUS_REJECTED, 'Rejected'),
    )

    PAYMENT_COD = 'COD'
    PAYMENT_UPI = 'UPI'
    PAYMENT_CARD = 'Card'
    PAYMENT_GOOGLEPAY = 'Google Pay'
    PAYMENT_CHOICES = (
        (PAYMENT_COD, 'Cash on Delivery'),
        (PAYMENT_UPI, 'UPI / Online Payment'),
        (PAYMENT_CARD, 'Debit/Credit Card'),
        (PAYMENT_GOOGLEPAY, 'Google Pay'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    address = models.TextField()
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    payment = models.CharField(max_length=50, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Google Pay transaction fields
    transaction_id = models.CharField(max_length=200, null=True, blank=True, help_text="Payment gateway transaction ID")
    payment_status = models.CharField(max_length=20, default='pending', help_text="Payment status: pending, completed, failed")
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Total order amount")

    def __str__(self):
        return f"Order by {self.name}"


class Review(models.Model):
    """Product Review Model"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5 stars"
    )
    title = models.CharField(max_length=200, help_text="Review title/summary")
    comment = models.TextField(help_text="Detailed review")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    verified_purchase = models.BooleanField(default=False, help_text="Verified purchase")
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['product', 'user']  # One review per user per product
    
    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.rating}★)"
    
    @property
    def star_range(self):
        """Returns range for displaying stars"""
        return range(1, 6)











