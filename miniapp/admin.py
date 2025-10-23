from django.contrib import admin
#from miniapp.models import ProductModel
from miniapp import models

# Register your models here.

#admin.site.register(ProductModel)
admin.site.register(models.ProductModel)
admin.site.register(models.CategoryModel)
