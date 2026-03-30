# S.I.T.A Website – Quick Start Guide

## 🎯 Quick Overview

You have a complete, production-ready website with **5 HTML pages**, **one CSS file**, **JavaScript for interactivity**, and an **optional Flask backend**.

---

## ⚡ 30-Second Quick Start

### Option A: Open Directly (Simplest)
```
Double-click: index.html
Done! Website opens in browser.
```

### Option B: Flask Server (Advanced)
```powershell
# In PowerShell, navigate to the folder:
cd "C:\Users\User\OneDrive\Desktop\S.I.T.A\SK1"

# Install Flask (one-time):
pip install flask

# Run server:
python app.py

# Open: http://localhost:5000
```

---

## 📄 Files Created

| File | Purpose |
|------|---------|
| `index.html` | Home page with hero section |
| `explore.html` | Odissi education & class info |
| `gallery.html` | Photo gallery with modal |
| `testimonials.html` | Student reviews + carousel |
| `contact.html` | Contact form + FAQs + map |
| `css/style.css` | All styling (1000+ lines) |
| `js/script.js` | Animations & interactivity |
| `app.py` | Flask routing (optional) |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |

---

## 🎨 What You Get

✅ **Premium Design**
- Divine, temple-inspired aesthetic
- Custom color palette (Ivory, Maroon, Gold, Black)
- Professional typography (Playfair Display, Poppins)

✅ **Functionality**
- Sticky navigation bar
- Smooth scrolling
- Gallery lightbox modal
- Testimonial carousel
- Contact form with validation
- Responsive grid layouts

✅ **Features**
- Mobile-first Bootstrap 5
- Fade-in animations on scroll
- Parallax hero effect
- CSS gradients & transitions
- Fully responsive (576px–1920px+)

✅ **Content**
- About S.I.T.A, Guru-Shishya tradition
- Odissi training components
- Dance positions & techniques
- Class levels & descriptions
- Gallery categories
- Student testimonials
- Contact info, map, FAQs

---

## 🖼️ Images

The website uses **placeholder images** from Unsplash. To add your own:

1. Download images (suggest 1200x800px for hero, 600x600px for gallery)
2. Save to `/images/` folder
3. In HTML, replace URLs with local paths:
   ```html
   <!-- Before -->
   <img src="https://images.unsplash.com/photo-...">
   
   <!-- After -->
   <img src="images/odissi-dancer.jpg">
   ```

---

## 🎨 Customize Colors

Open `css/style.css`, find line 6, edit:

```css
:root {
    --color-ivory: #F8F5F0;      /* Change this */
    --color-maroon: #5A0F1C;     /* Change this */
    --color-gold: #C9A646;       /* Change this */
    --color-black: #111111;      /* Change this */
}
```

All colors throughout the site update automatically!

---

## ✏️ Edit Content

### Homepage message?
Open `index.html`, find the text, edit directly.

### Change contact info?
Open `contact.html`, scroll to Contact Information section, update address/phone/email.

### Add a testimonial?
Open `testimonials.html`, copy a testimonial card, paste below, edit text.

### Change class prices?
Open `explore.html`, find "Class Levels" section, edit the pricing text.

---

## 🚀 Deployment (Choose One)

### For Static HTML Only:
**GitHub Pages** (free, easy)
1. Create GitHub account
2. Create new repo named `username.github.io`
3. Upload all files
4. Visit: `https://username.github.io`

### For Flask App:
**Heroku** (free tier available)
1. Create Heroku account
2. `heroku create your-app-name`
3. `git push heroku main`
4. Visit: `https://your-app-name.herokuapp.com`

---

## 🐛 Common Issues & Fixes

### Problem: "Page looks broken / styles missing"
**Solution:**
- Hard refresh browser: `Ctrl+Shift+Delete` then clear cache
- Check developer console (F12) for errors
- Verify `css/style.css` exists in the `css/` folder

### Problem: "Images not showing"
**Solution:**
- Check image paths use forward slashes: `images/photo.jpg`
- Verify image files exist in `/images/` folder
- Check file names match exactly (case-sensitive)

### Problem: "Form not working"
**Solution:**
- Open browser console (F12) → check for JavaScript errors
- Verify `js/script.js` is loaded
- Test form validation (try invalid email format first)

### Problem: "Flask won't start"
**Solution:**
```powershell
# Check Python installed
python --version

# Check Flask installed
pip list

# Install Flask if missing
pip install flask

# Try again
python app.py
```

### Problem: "Port 5000 already in use"
**Solution:**
```powershell
# Kill process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Or use different port
# In app.py, change: app.run(port=8000, ...)
```

---

## 📱 Test Responsiveness

### In Browser:
1. Open website
2. Press `F12` (Developer Tools)
3. Click mobile device icon (top-left)
4. Test different screen sizes:
   - Mobile: 375px width
   - Tablet: 768px width
   - Desktop: 1920px width

All should look perfect! ✨

---

## 🔗 Navigation Structure

```
Index (Home)
├─ Explore (Learn about Odissi)
├─ Gallery (View photos)
├─ Testimonials (Read reviews)
└─ Contact (Get in touch)
```

All pages linked in navbar. Perfect for user navigation.

---

## 💾 Backup & Version Control

### Using Git:
```powershell
# Initialize repository
git init

# Add all files
git add .

# First commit
git commit -m "S.I.T.A website v1.0"

# Later commits
git add .
git commit -m "Update testimonials"
```

---

## 🎯 Next Steps

### You should:
1. ✅ Test the website (open index.html)
2. ✅ Replace placeholder images with real images
3. ✅ Update contact information
4. ✅ Customize colors to match your brand
5. ✅ Add your own testimonials
6. ✅ Deploy (free options available)

### Optional Enhancements:
- Add email sending (Flask: use `smtplib` or SendGrid)
- Add student registration (Flask: use database)
- Add blog section (more HTML pages)
- Add admin panel (authenticate users)
- Add video content (embed YouTube)

---

## 📞 Support Resources

- **Bootstrap Docs**: https://getbootstrap.com/docs/5.0/
- **CSS Reference**: https://developer.mozilla.org/en-US/docs/Web/CSS
- **Flask Docs**: https://flask.palletsprojects.com/
- **HTML Reference**: https://html.spec.whatwg.org/

---

## ✨ You're All Set!

Everything is ready to go. Start with opening `index.html` in your browser!

**Questions?** Review the full README.md for detailed documentation.

**Happy dancing! 🎭**
