from django.urls import path
from miniapp import views

urlpatterns = [
    path('product/list/' ,views.ProductList),
    path('product/create/',views.ProductCreate),


    path('category/list/', views.CategoryList),
    path('category/create/', views.CategoryCreate),
    path('category/update/<int:pk>/',views.CategoryUpdate) ,
    path('category/delete/<int:pk>/',views.CategoryDelete),

]