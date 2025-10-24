from django.shortcuts import render,redirect
from .forms import CustomUserForm, ReviewForm
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm,PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.http import HttpResponse
from django.http import JsonResponse
import json
from django.shortcuts import redirect, get_object_or_404
from .models import Product
from django.http import HttpResponseRedirect
from .forms import ContactForm
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.conf import settings

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def adminlogin(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:  # only staff can login
            login(request, user)
            return redirect('/adminprofile/')  # redirect to admin panel
        else:
            return render(request, 'adminlogin.html', {"error": "Invalid credentials"})
    return render(request, 'adminlogin.html')





# index page view....
def index(request):
    products =Product.objects.filter(trending=1)
    return render(request, 'index.html', {"products": products})


#payment method view....
import razorpay
from django.conf import settings
from django.shortcuts import render

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def checkout(request):
    if request.method == "GET":
        amount = 10000  
        currency = "INR"
        order = client.order.create({
            "amount": amount,
            "currency": currency,
            "payment_capture": '1'
        })
        context = {
            "order_id": order['id'],
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "amount": amount,
        }
        return render(request, "checkout.html", context)

#cart view page.....
def cart_page(request):
    if request.user.is_authenticated:
        cart=Cart.objects.filter(user=request.user)
        return render(request, 'cart.html', {"cart": cart})
    else:
        return redirect("/")

#remove cart .........
def remove_cart(request, cid):
    cartitem = get_object_or_404(Cart, id=cid, user=request.user)
    cartitem.delete()
    return redirect("/cart")

def remove_cart(request,cid):
  cartitem=Cart.objects.get(id=cid)
  cartitem.delete()
  return redirect("/cart")
#/////////

#addto cart......
def add_to_cart(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data=json.load(request)
            product_qty=data['product_qty']
            product_id=data['pid']
            # print(request.user.id)
            product_status=Product.objects.get(id=product_id)
            if product_status:
                if Cart.objects.filter(user=request.user.id,product_id=product_id):
                    return JsonResponse({'status':'product allready in cart'}, status=200)
                else:
                    if product_status.quantity>=product_qty:
                        Cart.objects.create(user=request.user,product_id=product_id,product_qty=product_qty)
                    return JsonResponse({'status':' product Added  in cart'}, status=200)
            else:
                return JsonResponse({'status':' product stock not avaliable'}, status=200)          
        else:
         return JsonResponse({'status':'Login to Add Cart'}, status=200)            
    else:
        return JsonResponse({'status':'Invalid Acess'}, status=200)
    #/////////...

#register......
def register(request):
    form=CustomUserForm()
    if request.method=='POST':
        form=CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Registration sucess you can login now")
            return redirect('/login/')

    return render(request,'register.html',{'form':form})
#/////

#log out....
def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,"loggout sucessfully")
        return redirect("index")

#login page....
def login_page(request):
    if request.method=='POST':
        name=request.POST.get('username')
        pwd=request.POST.get('password')
        user=authenticate(request,username=name,password=pwd)
        if user is not None:
            login(request,user)
            messages.success(request,"Loggin in Successfull")
            return redirect("index")
        else:
            messages.error(request,"Invalid user name or password")
    return render(request,'login.html')

#collections....
def collections(request):
    category = Category.objects.filter(status=0)
    return render(request, 'collections.html', {"category": category})

def collectionsview(request,name):
   if(Category.objects.filter(name=name,status=0)):
        products = Product.objects.filter(Category_id__name=name)
        return render(request, 'products/home.html',{"products": products,"category_name":name})
   else:
     messages.warning(request,"No Such Category Found")
     return redirect('collections')
#//////

#product detail view....
def product_details(request,cname,pname):
    if(Category.objects.filter(name=cname,status=0)):
        if(Product.objects.filter(name=pname,status=0)):
            products=Product.objects.filter(name=pname,status=0).first()
            
            # Get reviews for this product
            reviews = Review.objects.filter(product=products).select_related('user')
            
            # Calculate average rating
            avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
            if avg_rating:
                avg_rating = round(avg_rating, 1)
            
            # Check if user has already reviewed
            user_review = None
            if request.user.is_authenticated:
                user_review = reviews.filter(user=request.user).first()
            
            context = {
                'products': products,
                'reviews': reviews,
                'avg_rating': avg_rating,
                'review_count': reviews.count(),
                'user_review': user_review
            }
            return render(request,'products/productdetails.html', context)
    else:
        messages.error(request,'No such Category Found')
        return redirect('collections')
    
#search.....view
def search(request):
    query = request.GET.get('query')
    products = []  

    if query:
    
        products = Product.objects.filter(name__icontains=query)

    return render(request, 'search.html', {'products': products, 'query': query})
    
#////////
    
    #changepassword///
def changepassword(request):
    if request.method=='POST':
        form=PasswordChangeForm(user=request.user,data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request,form.user)
            # messages.success(request,'Reset password successfully')
        return redirect('login')
    else:
        form=PasswordChangeForm(user=request.user)
    return render(request,'changepassword.html',{'form':form})

#///

#/chechout//
def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')  
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

#///////






# views.py
from django.shortcuts import render
from .models import Cart  # adjust based on your app

def cartsummary(request):
    cart = Cart.objects.filter(user=request.user)  # fetch logged-in user cart
    return render(request, "cartsummary.html", {"cart": cart})


from django.shortcuts import render, redirect
from .models import Cart

from django.shortcuts import render, redirect
from .models import Order

def check(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        city = request.POST.get('city')
        phone = request.POST.get('phone')
        payment = request.POST.get('payment')
        transaction_id = request.POST.get('transaction_id', '')
        payment_status = request.POST.get('payment_status', 'pending')

        # Calculate total from cart
        total = 0
        if request.user.is_authenticated:
            cart_items = Cart.objects.filter(user=request.user)
            total = sum(item.total_cost for item in cart_items)

        # Create order
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            address=address,
            city=city,
            phone=phone,
            payment=payment,
            transaction_id=transaction_id if transaction_id else None,
            payment_status=payment_status,
            total_amount=total,
        )
        
        # Clear cart after order
        if request.user.is_authenticated:
            Cart.objects.filter(user=request.user).delete()
        
        messages.success(request, 'Order placed successfully! Track your order status in My Orders.')
        return redirect('my_orders')

    # Get cart items for checkout page
    cart_items = []
    total = 0
    if request.user.is_authenticated:
        cart_items = Cart.objects.filter(user=request.user)
        total = sum(item.total_cost for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total': total,
        'google_pay_merchant_id': settings.GOOGLE_PAY_MERCHANT_ID,
        'google_pay_merchant_name': settings.GOOGLE_PAY_MERCHANT_NAME,
        'google_pay_environment': settings.GOOGLE_PAY_ENVIRONMENT,
    }
    return render(request, 'check.html', context)


def summary(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'summary.html', {'orders': orders})


@login_required
def my_orders(request):
    """Display user's order history with status"""
    if request.user.is_authenticated:
        orders = Order.objects.filter(user=request.user).order_by('-created_at')
    else:
        orders = Order.objects.none()
    
    context = {
        'orders': orders
    }
    return render(request, 'my_orders.html', context)





from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from shop.models import Order, Category, Product
from django.contrib.auth.models import User

def adminlogin(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:  # only staff can login
            login(request, user)
            return redirect('adminprofile')  # redirect to admin panel
        else:
            return render(request, 'adminlogin.html', {"error": "Invalid credentials"})
    return render(request, 'adminlogin.html')

@login_required
@user_passes_test(lambda u: u.is_authenticated and u.is_staff)
def adminprofile(request):
    categories_count = Category.objects.count()
    products_count = Product.objects.count()
    pending_orders_count = Order.objects.filter(status=Order.STATUS_PENDING).count()
    users = User.objects.all().order_by('-date_joined')[:25]
    categories = Category.objects.all().order_by('-id')[:25]
    products = Product.objects.all().order_by('-id')[:25]
    orders = Order.objects.all().order_by('-created_at')[:25]
    context = {
        'categories_count': categories_count,
        'products_count': products_count,
        'pending_orders_count': pending_orders_count,
        'users': users,
        'categories': categories,
        'products': products,
        'orders': orders,
    }
    return render(request, 'adminprofile.html', context)

def _is_staff(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(_is_staff)
def admin_orders(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'admin_orders.html', {'orders': orders})

@login_required
@user_passes_test(_is_staff)
def accept_order(request, order_id):
    order = Order.objects.filter(id=order_id).first()
    if order:
        order.status = Order.STATUS_ACCEPTED
        order.save(update_fields=['status'])
    return redirect('admin_orders')

@login_required
@user_passes_test(_is_staff)
def reject_order(request, order_id):
    order = Order.objects.filter(id=order_id).first()
    if order:
        order.status = Order.STATUS_REJECTED
        order.save(update_fields=['status'])
    return redirect('admin_orders')


# ============== REVIEW MANAGEMENT ==============

@login_required
def add_review(request, product_id):
    """Add or update a product review"""
    product = get_object_or_404(Product, id=product_id)
    
    # Check if user already reviewed
    existing_review = Review.objects.filter(product=product, user=request.user).first()
    
    if request.method == 'POST':
        if existing_review:
            form = ReviewForm(request.POST, instance=existing_review)
            action = 'updated'
        else:
            form = ReviewForm(request.POST)
            action = 'added'
        
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, f'Review {action} successfully!')
            return redirect('product_details', cname=product.Category.name, pname=product.name)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ReviewForm(instance=existing_review) if existing_review else ReviewForm()
    
    context = {
        'form': form,
        'product': product,
        'editing': bool(existing_review)
    }
    return render(request, 'add_review.html', context)


@login_required
def delete_review(request, review_id):
    """Delete a review"""
    review = get_object_or_404(Review, id=review_id, user=request.user)
    product = review.product
    
    if request.method == 'POST':
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('product_details', cname=product.Category.name, pname=product.name)
    
    return render(request, 'delete_review.html', {'review': review})
