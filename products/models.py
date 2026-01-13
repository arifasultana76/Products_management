from django.db import models

class ProductModel(models.Model):
    name=models.CharField(max_length=100,null=True)
    description=models.TextField(max_length=200,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2,null=True)
    product_image=models.ImageField(upload_to='product_image',null=True)
    production_date=models.DateTimeField(null=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return self.name
    
