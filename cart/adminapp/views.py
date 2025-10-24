from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
from shop.models import Order, Category, Product, Review
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import CategoryForm, ProductForm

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


# ============== CATEGORY MANAGEMENT ==============

@login_required
@user_passes_test(_is_staff)
def category_list(request):
    """Display all categories"""
    categories = Category.objects.all().order_by('-id')
    return render(request, 'admin_categories.html', {'categories': categories})


@login_required
@user_passes_test(_is_staff)
def category_create(request):
    """Create a new category"""
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category created successfully!')
            return redirect('category_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CategoryForm()
    return render(request, 'admin_category_form.html', {'form': form, 'action': 'Create'})


@login_required
@user_passes_test(_is_staff)
def category_edit(request, category_id):
    """Edit an existing category"""
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('category_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'admin_category_form.html', {
        'form': form, 
        'action': 'Edit', 
        'category': category
    })


@login_required
@user_passes_test(_is_staff)
def category_delete(request, category_id):
    """Delete a category"""
    category = get_object_or_404(Category, id=category_id)
    if request.method == 'POST':
        category_name = category.name
        category.delete()
        messages.success(request, f'Category "{category_name}" deleted successfully!')
        return redirect('category_list')
    return render(request, 'admin_category_delete.html', {'category': category})


# ============== PRODUCT MANAGEMENT ==============

@login_required
@user_passes_test(_is_staff)
def product_list(request):
    """Display all products"""
    products = Product.objects.all().order_by('-id')
    return render(request, 'admin_products.html', {'products': products})


@login_required
@user_passes_test(_is_staff)
def product_create(request):
    """Create a new product"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product created successfully!')
            return redirect('product_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ProductForm()
    return render(request, 'admin_product_form.html', {'form': form, 'action': 'Create'})


@login_required
@user_passes_test(_is_staff)
def product_edit(request, product_id):
    """Edit an existing product"""
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('product_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ProductForm(instance=product)
    return render(request, 'admin_product_form.html', {
        'form': form, 
        'action': 'Edit', 
        'product': product
    })


@login_required
@user_passes_test(_is_staff)
def product_delete(request, product_id):
    """Delete a product"""
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Product "{product_name}" deleted successfully!')
        return redirect('product_list')
    return render(request, 'admin_product_delete.html', {'product': product})


# ============== REVIEW MANAGEMENT ==============

@login_required
@user_passes_test(_is_staff)
def review_list(request):
    """Display all reviews"""
    reviews = Review.objects.all().select_related('product', 'user').order_by('-created_at')
    return render(request, 'admin_reviews.html', {'reviews': reviews})


@login_required
@user_passes_test(_is_staff)
def review_delete(request, review_id):
    """Delete a review (admin only)"""
    review = get_object_or_404(Review, id=review_id)
    if request.method == 'POST':
        product_name = review.product.name
        user_name = review.user.username
        review.delete()
        messages.success(request, f'Review by {user_name} for "{product_name}" deleted successfully!')
        return redirect('admin_review_list')
    return render(request, 'admin_review_delete.html', {'review': review})


@login_required
@user_passes_test(_is_staff)
def review_toggle_verified(request, review_id):
    """Toggle verified purchase status"""
    review = get_object_or_404(Review, id=review_id)
    review.verified_purchase = not review.verified_purchase
    review.save()
    status = "verified" if review.verified_purchase else "unverified"
    messages.success(request, f'Review marked as {status}!')
    return redirect('admin_review_list')
