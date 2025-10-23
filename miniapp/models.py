from django.db import models

# Create your models here.


class CategoryModel(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Name is {self.name} Description: {self.description} "    


class ProductModel(models.Model):
    name = models.CharField(max_length=200)
    regular_price = models.IntegerField(default=0)
    category = models.ForeignKey(CategoryModel,on_delete=models.CASCADE, null=True)
    sale_price = models.IntegerField(default=0,null=True)
    image = models.ImageField(null=True,upload_to='product_image',blank=True)

     
    def __str__(self):
        return f"Name is  {self.name} , Regular Price is  {self.regular_price} , Category  is {self.category} , Sale price is {self.sale_price}  "




   