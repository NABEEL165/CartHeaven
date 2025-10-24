# 🎯 Step-by-Step Guide: GitHub to Live Website

## 📋 What You Need
- GitHub account (free): https://github.com/signup
- Render account (free): https://render.com/register
- 20 minutes of time

---

## 🔷 PART 1: PUSH TO GITHUB (5 minutes)

### Step 1: Open PowerShell
Press `Windows Key + X` → Select "Windows PowerShell" or "Terminal"

### Step 2: Navigate to Project
Copy and paste this command:
```powershell
cd "c:\my projects\e-commerce project\e-commerce project\cart"
```
Press Enter

### Step 3: Initialize Git
Copy and paste these commands ONE BY ONE:

```powershell
git init
```
Press Enter, wait for it to finish

```powershell
git add .
```
Press Enter, wait for it to finish

```powershell
git commit -m "Initial commit: E-commerce Django Project"
```
Press Enter, wait for it to finish

### Step 4: Create GitHub Repository

1. Open browser and go to: **https://github.com/new**
2. Fill in:
   - **Repository name:** `django-ecommerce-store`
   - **Description:** `Full-featured e-commerce web application`
   - **Public** (recommended for portfolio) or Private
   - **DO NOT** check any boxes below
3. Click **"Create repository"**

### Step 5: Connect to GitHub

After creating repository, GitHub shows you commands. They look like this:

```
…or push an existing repository from the command line

git remote add origin https://github.com/YOUR_USERNAME/django-ecommerce-store.git
git branch -M main
git push -u origin main
```

**IMPORTANT:** Copy the commands that have YOUR username (not mine!)

Example if your username is "johndoe":
```powershell
git remote add origin https://github.com/johndoe/django-ecommerce-store.git
git branch -M main
git push -u origin main
```

Paste these commands in PowerShell and press Enter.

**First time?** Git might ask for your credentials:
- Username: Your GitHub username
- Password: Use a **Personal Access Token** (not your password)
  - Get token: https://github.com/settings/tokens
  - Click "Generate new token (classic)"
  - Select "repo" scope
  - Copy the token and paste it as password

✅ **Success!** Your code is now on GitHub!

---

## 🔷 PART 2: DEPLOY TO RENDER (10 minutes)

### Step 1: Sign Up on Render

1. Go to: **https://render.com/register**
2. Click **"Sign in with GitHub"**
3. Authorize Render to access your GitHub

### Step 2: Create Web Service

1. On Render dashboard, click **"New +"** button (top right)
2. Select **"Web Service"**
3. You'll see a list of your GitHub repositories
4. Find `django-ecommerce-store` and click **"Connect"**

### Step 3: Configure Your Service

Fill in these fields EXACTLY:

**Name:** `django-ecommerce` (or your choice - this will be your URL)

**Region:** Select closest to you (e.g., Oregon for US West)

**Branch:** `main`

**Runtime:** `Python 3`

**Build Command:** Copy and paste this EXACTLY:
```
pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
```

**Start Command:** Copy and paste this EXACTLY:
```
gunicorn cart.wsgi:application
```

**Instance Type:** `Free`

### Step 4: Add Environment Variables

Scroll down to **"Environment Variables"**

Click **"Add Environment Variable"** and add these ONE BY ONE:

**Variable 1:**
- Key: `SECRET_KEY`
- Value: Go to https://djecrety.ir/ → click "Generate" → copy the key

**Variable 2:**
- Key: `DEBUG`
- Value: `False`

**Variable 3:**
- Key: `ALLOWED_HOSTS`
- Value: `django-ecommerce.onrender.com` (replace with YOUR app name)

**Variable 4:**
- Key: `PYTHON_VERSION`
- Value: `3.13.1`

### Step 5: Create Service

1. Click **"Create Web Service"** button at the bottom
2. Wait for deployment (this takes 5-10 minutes)
3. You'll see logs showing the build progress
4. When you see: **"Your service is live 🎉"** - it's ready!

### Step 6: Access Your Live Site

Your website is now live at:
```
https://django-ecommerce.onrender.com
```
(Replace `django-ecommerce` with YOUR app name)

### Step 7: Create Admin Account

1. On Render dashboard, go to your web service
2. Click **"Shell"** tab on the left
3. Click **"Launch Shell"**
4. Type this command and press Enter:
```bash
python manage.py createsuperuser
```
5. Enter:
   - Username: `admin`
   - Email: `admin@example.com`
   - Password: (your choice)
   - Password confirmation: (same password)

### Step 8: Add Sample Products

In the same shell, type:
```bash
python manage.py populate_data
```
Press Enter and wait. This adds 6 categories and 22 products!

---

## 🎉 YOU'RE DONE!

### Your Live Links:

**Main Website:**
```
https://your-app-name.onrender.com
```

**Admin Panel:**
```
https://your-app-name.onrender.com/adminapp/adminlogin/
```

**GitHub Repository:**
```
https://github.com/YOUR_USERNAME/django-ecommerce-store
```

---

## ✅ Test Your Website

Visit these pages to make sure everything works:

1. **Homepage:** `https://your-app-name.onrender.com/`
2. **Categories:** `https://your-app-name.onrender.com/collections/`
3. **Admin Login:** `https://your-app-name.onrender.com/adminapp/adminlogin/`

---

## 🔄 Making Updates Later

Whenever you make changes to your code:

1. **In PowerShell:**
```powershell
cd "c:\my projects\e-commerce project\e-commerce project\cart"
git add .
git commit -m "Description of what you changed"
git push origin main
```

2. **Render automatically redeploys!** (takes 2-3 minutes)

---

## 🆘 Troubleshooting

### Problem: "Application failed to start"
**Solution:** Check the logs on Render dashboard for error messages

### Problem: Static files (CSS) not loading
**Solution:** In Render shell, run:
```bash
python manage.py collectstatic --noinput
```

### Problem: Database error
**Solution:** Run migrations in Render shell:
```bash
python manage.py migrate
```

### Problem: Can't push to GitHub
**Solution:** Make sure you used Personal Access Token, not password

---

## 📱 Share Your Project

Update your README.md with the live links:

1. Edit `README.md` file
2. Find: `**Live Site:** [Coming Soon]`
3. Replace with: `**Live Site:** https://your-actual-url.onrender.com`
4. Save and push:
```powershell
git add README.md
git commit -m "Added live deployment link"
git push origin main
```

---

## 🌟 What You've Achieved

✅ Professional GitHub repository
✅ Live website anyone can visit
✅ Free hosting on Render
✅ Auto-deployment from GitHub
✅ SSL certificate (HTTPS)
✅ Portfolio-ready project!

---

**🎊 Congratulations! You're now a deployed developer!**

Add this project to your resume and share the link on LinkedIn!
