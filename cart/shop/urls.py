"""
URL configuration for cart project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .import views
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView


urlpatterns = [
    # Root URL - Redirect to index
    path('', RedirectView.as_view(url='/index/', permanent=False), name='home'),
    
    # Home and Shop
    path('index/', views.index, name='index'),
    path('collections/', views.collections, name='collections'),
    path('collections/<str:name>', views.collectionsview, name='collections'),
    path('collections/<str:cname>/<str:pname>', views.product_details, name='product_details'),
    path('search/', views.search, name='search'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('changepassword/', views.changepassword, name="changepassword"),
    
    # Cart and Checkout
    path('addtocart', views.add_to_cart, name='addtocart'),
    path('cart/', views.cart_page, name='cart'),
    path('remove_cart/<str:cid>', views.remove_cart, name='remove_cart'),
    path('cartsummary/', views.cartsummary, name="cartsummary"),
    path('checkout/', views.checkout, name='checkout'),
    path('check/', views.check, name='check'),
    path('summary/', views.summary, name='order_summary'),
    path('my-orders/', views.my_orders, name='my_orders'),
    
    # Contact
    path('contact/', views.contact, name='contact'),
    
    # Reviews
    path('product/<int:product_id>/review/add/', views.add_review, name='add_review'),
    path('review/<int:review_id>/delete/', views.delete_review, name='delete_review'),
    
    # Admin (duplicated in adminapp but keeping for compatibility)
    path('adminlogin/', views.adminlogin, name='adminlogin'),
    path('adminprofile/', views.adminprofile, name='adminprofile'),
    path('orders/', views.admin_orders, name='admin_orders'),
    path('orders/<int:order_id>/accept/', views.accept_order, name='accept_order'),
    path('orders/<int:order_id>/reject/', views.reject_order, name='reject_order'),
]
if settings.DEBUG:
    urlpatterns+=static(settings.STATIC_URL,document_root=settings.STATIC_ROOT)
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
