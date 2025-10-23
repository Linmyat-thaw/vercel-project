from django.shortcuts import render,redirect
from miniapp.models import *

# Create your views here.

def Index(request):
    return render(request, 'index.html')

def ProductList(request):
        products = ProductModel.objects.all()
        return render(request, 'product_list.html',{"products":products})

def ProductCreate(request):
    return render(request, 'product_create.html')

def CategoryList(request):
        category = CategoryModel.objects.all()
        return render(request, 'category_list.html', {"category": category})

def CategoryCreate(request):
        
    if request.method == "GET":
        return render(request, 'category_create.html')
    if request.method == "POST":
         category = CategoryModel.objects.create(
              name = request.POST.get('name'),
              description = request.POST.get('description'),
         )
         category.save()
         return redirect('/')

def CategoryUpdate(request,pk):
     category = CategoryModel.objects.get(id = pk)
     if request.method == "GET":
          return render (request,"category_update.html",{"category":category})
     if request.method == "POST":
          category.name = request.POST.get('name')
          category.description = request.POST.get('description')
          category.save()
          return redirect('/')
     

def CategoryDelete(request,pk):
     category = CategoryModel.objects.get(id = pk)
     category.delete()
     return redirect('/')

