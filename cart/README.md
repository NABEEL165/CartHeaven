# 🛒 E-Commerce Django Project

A full-featured e-commerce web application built with Django, featuring product management, shopping cart, order processing, and user reviews.

![Django](https://img.shields.io/badge/Django-5.1.5-green.svg)
![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

### Customer Features
- 🏠 **Homepage** with trending products and categories
- 🔍 **Product Search** and filtering
- 📦 **Product Categories** with detailed views
- 🛍️ **Shopping Cart** with real-time updates
- 💳 **Checkout Process** with multiple payment options (COD, UPI, Card)
- 📝 **Product Reviews** with star ratings
- 👤 **User Authentication** (Login, Register, Password Change)
- 📊 **Order Tracking** for customers
- ⭐ **Product Ratings** and verified purchase badges

### Admin Features
- 📊 **Dashboard** with statistics and quick actions
- 🏷️ **Category Management** (Create, Edit, Delete)
- 📦 **Product Management** (Full CRUD operations)
- 🛒 **Order Management** (Accept/Reject orders)
- 💬 **Review Management** (Moderate and verify reviews)
- 📈 **Inventory Tracking**
- 🎯 **Trending Products** marking

## 🚀 Live Demo

**Live Site:** [Coming Soon - Deploy and add your link here]

**Admin Panel:** `/adminapp/adminlogin/`

## 📸 Screenshots

*(Add screenshots of your project here)*

## 🛠️ Tech Stack

- **Backend:** Django 5.1.5
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Database:** SQLite (Development) / PostgreSQL (Production)
- **Icons:** Font Awesome
- **Deployment:** Ready for Render, Railway, or PythonAnywhere

## 📋 Prerequisites

- Python 3.13+
- pip (Python package manager)
- Git

## 💻 Local Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

### 6. Populate Sample Data (Optional)

```bash
python manage.py populate_data
```

This will create:
- 6 categories (Electronics, Clothing, Home & Kitchen, Books, Sports & Outdoors, Beauty & Personal Care)
- 22 sample products

### 7. Run Development Server

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

## 📁 Project Structure

```
cart/
├── adminapp/              # Admin application
│   ├── views.py          # Admin views
│   ├── forms.py          # Admin forms
│   └── urls.py           # Admin URL patterns
├── cart/                  # Project configuration
│   ├── settings.py       # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py           # WSGI configuration
├── shop/                  # Main shop application
│   ├── models.py         # Database models
│   ├── views.py          # Shop views
│   ├── forms.py          # Shop forms
│   ├── urls.py           # Shop URL patterns
│   ├── templates/        # HTML templates
│   ├── static/           # Static files (CSS, JS, images)
│   ├── templatetags/     # Custom template filters
│   └── management/       # Custom management commands
│       └── commands/
│           └── populate_data.py
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (for production)
DATABASE_URL=your-database-url

# Email settings (optional)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## 📱 Main URLs

| Page | URL |
|------|-----|
| Homepage | `/` or `/index/` |
| Categories | `/collections/` |
| Products by Category | `/collections/<category_name>/` |
| Product Details | `/collections/<category>/<product>/` |
| Search | `/search/` |
| Cart | `/cart/` |
| Checkout | `/check/` |
| My Orders | `/myorders/` |
| User Login | `/login/` |
| User Register | `/register/` |
| Admin Login | `/adminapp/adminlogin/` |
| Admin Dashboard | `/adminapp/adminprofile/` |
| Manage Categories | `/adminapp/categories/` |
| Manage Products | `/adminapp/products/` |
| Manage Orders | `/adminapp/orders/` |

## 🎨 Features in Detail

### Product Management
- Add/Edit/Delete products
- Image upload support
- Original and selling price
- Stock management
- Trending product marking
- Show/Hide products

### Order Processing
- Multiple payment methods
- Order status tracking (Pending, Accepted, Rejected)
- Order history for users
- Admin order management

### Review System
- 5-star rating system
- Review title and detailed comment
- Verified purchase badges
- One review per product per user
- Admin moderation

## 🚀 Deployment

### Deploy to Render

1. Create account on [Render](https://render.com)
2. Create new Web Service
3. Connect your GitHub repository
4. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn cart.wsgi:application`
5. Add environment variables
6. Deploy!

### Deploy to Railway

1. Create account on [Railway](https://railway.app)
2. Create new project
3. Connect GitHub repository
4. Add PostgreSQL database
5. Configure environment variables
6. Deploy!

### Deploy to PythonAnywhere

1. Create account on [PythonAnywhere](https://www.pythonanywhere.com)
2. Upload code via Git
3. Create virtual environment
4. Configure WSGI file
5. Set up static files
6. Reload web app

## 📚 Documentation

- [Quick Start Guide](QUICK_START.md)
- [Admin Dashboard Guide](ADMIN_DASHBOARD_GUIDE.md)
- [Checkout & Review Guide](CHECKOUT_REVIEW_GUIDE.md)
- [User Order Tracking](USER_ORDER_TRACKING.md)
- [Project Summary](PROJECT_SUMMARY.md)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Documentation
- Font Awesome for icons
- All contributors and supporters

## 📞 Support

For support, email your.email@example.com or create an issue in the repository.

---

⭐ If you like this project, please give it a star on GitHub!
