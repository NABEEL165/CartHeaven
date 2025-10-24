# ✅ Working URLs Guide

## 🏠 Main Website URLs

### Homepage
- `http://127.0.0.1:8000/` → Redirects to index
- `http://127.0.0.1:8000/index/` → Homepage

### Categories & Products
- `http://127.0.0.1:8000/collections/` → All categories
- `http://127.0.0.1:8000/collections/Electronics/` → Electronics category products
- `http://127.0.0.1:8000/collections/Clothing/` → Clothing category products
- `http://127.0.0.1:8000/collections/Home%20&%20Kitchen/` → Home & Kitchen products
- `http://127.0.0.1:8000/collections/Books/` → Books category
- `http://127.0.0.1:8000/collections/Sports%20&%20Outdoors/` → Sports category
- `http://127.0.0.1:8000/collections/Beauty%20&%20Personal%20Care/` → Beauty products

### Product Details (Example)
- `http://127.0.0.1:8000/collections/Electronics/iPhone%2015%20Pro/`
- `http://127.0.0.1:8000/collections/Clothing/Men's%20Leather%20Jacket/`
- `http://127.0.0.1:8000/collections/Books/Atomic%20Habits/`

### Shopping & Checkout
- `http://127.0.0.1:8000/cart/` → View cart
- `http://127.0.0.1:8000/cartsummary/` → Cart summary
- `http://127.0.0.1:8000/check/` → Checkout page
- `http://127.0.0.1:8000/my-orders/` → My orders (requires login)

### User Authentication
- `http://127.0.0.1:8000/register/` → Register new account
- `http://127.0.0.1:8000/login/` → User login
- `http://127.0.0.1:8000/logout/` → Logout
- `http://127.0.0.1:8000/changepassword/` → Change password

### Other
- `http://127.0.0.1:8000/search/` → Search products
- `http://127.0.0.1:8000/contact/` → Contact form

---

## 👨‍💼 Admin URLs

### Admin Panel (Custom)
- `http://127.0.0.1:8000/adminapp/adminlogin/` → Admin login
- `http://127.0.0.1:8000/adminapp/adminprofile/` → Admin dashboard
- `http://127.0.0.1:8000/adminapp/categories/` → Manage categories
- `http://127.0.0.1:8000/adminapp/products/` → Manage products
- `http://127.0.0.1:8000/adminapp/orders/` → Manage orders
- `http://127.0.0.1:8000/adminapp/reviews/` → Manage reviews

### Django Admin (Default)
- `http://127.0.0.1:8000/admin/` → Django admin panel

---

## 📊 Quick Test Checklist

Test these URLs to verify everything works:

1. **Homepage:** http://127.0.0.1:8000/
2. **Categories:** http://127.0.0.1:8000/collections/
3. **Sample Product:** http://127.0.0.1:8000/collections/Electronics/iPhone%2015%20Pro/
4. **Cart:** http://127.0.0.1:8000/cart/
5. **Admin Login:** http://127.0.0.1:8000/adminapp/adminlogin/

---

## 🔧 Issue Fixed

**Problem:** 404 error on root URL (`http://127.0.0.1:8000/`)

**Solution:** Added redirect from root (`/`) to `/index/`

**Now working:**
- ✅ `http://127.0.0.1:8000/` → Automatically redirects to index
- ✅ All pages loading correctly
- ✅ No static files warnings
- ✅ Images showing (with placeholders)

---

## 💡 Development Tips

### Testing Products by Category
Replace spaces with `%20` in URLs:
- "Home & Kitchen" → `Home%20&%20Kitchen`
- "Sports & Outdoors" → `Sports%20&%20Outdoors`

### Adding Products to Cart
1. Go to any product detail page
2. Set quantity
3. Click "Add to Cart"
4. View cart at: `http://127.0.0.1:8000/cart/`

### Admin Access
**Default credentials** (if you created superuser):
- Username: admin
- Password: (what you set during `createsuperuser`)

If you haven't created a superuser yet:
```bash
python manage.py createsuperuser
```

---

## 📦 Current Database Content

### Categories (6):
1. Electronics
2. Clothing
3. Home & Kitchen
4. Books
5. Sports & Outdoors
6. Beauty & Personal Care

### Products (22):
- iPhone 15 Pro
- Samsung Galaxy S24
- MacBook Air M3
- Sony WH-1000XM5
- iPad Pro 12.9"
- Men's Leather Jacket
- Women's Summer Dress
- Men's Running Shoes
- Women's Yoga Pants
- Keurig Coffee Maker
- Ninja Air Fryer
- Dyson Vacuum Cleaner
- Instant Pot Duo
- Atomic Habits
- The Psychology of Money
- Harry Potter Box Set
- Yoga Mat Premium
- Camping Tent 4-Person
- Adjustable Dumbbells Set
- Revitalizing Face Serum
- Electric Toothbrush
- Hair Dryer Professional

---

**🎉 All URLs are now working! No more 404 errors!**
