# S.I.T.A – School of Indian Traditional Arts
## Premium Odissi Dance Academy Website

A fully responsive, premium multi-page website for showcasing classical Odissi dance training with divine, temple-inspired design.

---

## 📋 Project Overview

**S.I.T.A** is a beautifully designed website for a classical Odissi dance academy featuring:

- ✨ Premium, elegant design inspired by Odisha temple carvings
- 🎨 Custom color palette (Ivory, Deep Maroon, Antique Gold, Black)
- 📱 Fully responsive design (mobile, tablet, desktop)
- 🎭 Multi-page structure with smooth navigation
- 💬 Interactive testimonials carousel
- 🖼️ Gallery with lightbox modal effects
- 📝 Contact form with validation
- 🗺️ Embedded Google Maps
- ⚡ Smooth animations and transitions
- 🚀 Optional Flask backend for routing

---

## 📁 Project Structure

```
SK1/
├── index.html                 # Home page
├── explore.html               # Explore Odissi Dance
├── gallery.html               # Photo Gallery
├── testimonials.html          # Student Testimonials
├── contact.html               # Contact & FAQs
│
├── css/
│   └── style.css              # All styling (1000+ lines)
│
├── js/
│   └── script.js              # Interactive features & animations
│
├── app.py                      # Flask application (optional)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── images/                     # (Add images here)
    └── [placeholder for user images]
```

---

## 🎨 Design Features

### Color Palette
- **Ivory** (#F8F5F0) – Background/Base
- **Deep Maroon** (#5A0F1C) – Primary Headings
- **Antique Gold** (#C9A646) – Accents & CTA
- **Black** (#111111) – Text/Contrast

### Typography
- **Headings**: Playfair Display, Cinzel (serif)
- **Body**: Poppins, Open Sans (sans-serif)

### Visual Elements
- Soft gradients and subtle textures
- Smooth hover effects and transitions
- Fade-in animations on scroll
- Parallax scrolling on hero section
- Gallery lightbox modal
- Sticky navigation bar

---

## 🚀 Getting Started

### Option 1: Static HTML (No Backend Required)

Simply open the website directly in a browser:

1. **Navigate to the project folder**
   ```bash
   cd "c:\Users\User\OneDrive\Desktop\S.I.T.A\SK1"
   ```

2. **Open in browser**
   - Double-click `index.html`, OR
   - Right-click → Open with → Browser

3. **Navigate pages** using the navigation menu

**Note**: Contact form validation works, but form submission just shows a success message (no backend).

---

### Option 2: Flask Application (With Backend Routing)

#### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

#### Installation Steps

1. **Open terminal/PowerShell in the project folder**
   ```bash
   cd "c:\Users\User\OneDrive\Desktop\S.I.T.A\SK1"
   ```

2. **Install Flask** (if not already installed)
   ```bash
   pip install flask
   ```

3. **Run the Flask application**
   ```bash
   python app.py
   ```

4. **Open in browser**
   - Navigate to: `http://localhost:5000`
   - Or: `http://127.0.0.1:5000`

5. **Stop the server**
   - Press `Ctrl + C` in the terminal

#### Flask Features
- **Routes**: `/`, `/explore`, `/gallery`, `/testimonials`, `/contact`
- **API Endpoints**:
  - `POST /api/contact` – Contact form submission
  - `POST /api/newsletter` – Newsletter subscription
  - `GET /api/classes` – Fetch available classes
  - `GET /api/testimonials` – Fetch testimonials

#### Example cURL requests:
```bash
# Get classes
curl http://localhost:5000/api/classes

# Submit contact form
curl -X POST http://localhost:5000/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","subject":"Inquiry","message":"Hello"}'
```

---

## 📄 Page Descriptions

### 1. **Home (index.html)**
- Hero section with dancer image
- About S.I.T.A (Mission, Vision, Values)
- Guru-Shishya Parampara tradition
- Training components (Nritta, Nritya, Abhinaya)
- Call-to-action buttons

### 2. **Explore (explore.html)**
- History of Odissi Dance
- Key positions: Tribhangi & Chauka
- Abhinaya (Expression & Emotion)
- Classical Repertoire pieces
- Class Levels (Beginner, Intermediate, Advanced)

### 3. **Gallery (gallery.html)**
- 12-item responsive photo grid
- Hover zoom effects
- Lightbox modal for full-size viewing
- Photo categories
- Keyboard/mouse navigation support

### 4. **Testimonials (testimonials.html)**
- Bootstrap carousel with 5 testimonials
- Keyboard navigation (Arrow keys)
- Performance statistics
- 6 additional success story cards
- Star ratings

### 5. **Contact (contact.html)**
- Contact information (Address, Phone, Email, Hours)
- Contact form with validation
- Embedded Google Map (Puri, Odisha location)
- FAQs accordion section
- Newsletter subscription

---

## ✨ Functionality

### JavaScript Features
1. **Smooth Scrolling** – HTML5 scroll-behavior on all links
2. **Fade-in Animations** – Elements animate in when scrolled into view
3. **Gallery Modal** – Click images to view in full-screen lightbox
4. **Form Validation** – Client-side validation with error messages
5. **Navbar Active State** – Highlights current page in navigation
6. **Parallax Effect** – Hero image moves slower than scroll speed
7. **Carousel Control** – Keyboard arrow keys to navigate testimonials
8. **Responsive Menu** – Auto-collapses on link click (mobile)

### CSS Features
1. **Flexbox & Grid Layouts** – Modern, responsive design
2. **Gradient Backgrounds** – Linear gradients with transparency
3. **Drop Shadows** – Subtle shadows for depth
4. **Hover Effects** – Cards lift up, buttons scale and change color
5. **Media Queries** – Breakpoints at 576px, 768px, 992px
6. **CSS Custom Properties** – Easy color/font customization
7. **Smooth Transitions** – All interactive elements have 0.3s transitions

---

## 🖼️ Image Placeholder URLs

The website uses high-quality placeholder images from Unsplash:

```
Odissi Dancer: https://images.unsplash.com/photo-1599642860657-f14ff65bc42d
Dance History: https://images.unsplash.com/photo-1577459215049-0b2962bad8c0
Classical Expression: https://images.unsplash.com/photo-1512300569298-338b90f62262
Dance Performance: https://images.unsplash.com/photo-1516062423079-7ca13cdc7f5a
```

**To use custom images:**
1. Download high-resolution images (suggested: 1200x800px or 600x600px for gallery)
2. Save to `/images/` folder
3. Replace URLs in HTML files with: `src="images/your-image.jpg"`

**Recommended sources:**
- Unsplash: https://unsplash.com
- Pexels: https://pexels.com
- Pixabay: https://pixabay.com

Search keywords: "Odissi dance", "Indian classical dance", "temple dance"

---

## 🎯 Customization Guide

### Colors
Edit the root variables in `css/style.css`:
```css
:root {
    --color-ivory: #F8F5F0;
    --color-maroon: #5A0F1C;
    --color-gold: #C9A646;
    --color-black: #111111;
}
```

### Fonts
Google Fonts are used. Change in `<link>` tags in HTML files or CSS:
```css
--font-heading: 'Playfair Display', serif;
--font-body: 'Poppins', sans-serif;
```

### Content
- Edit text in HTML files directly
- Update contact information in `contact.html`
- Modify class descriptions in `explore.html`
- Add/remove testimonials in `testimonials.html`

### Images
- Replace placeholder URLs with actual image paths
- Maintain aspect ratios for best results
- Optimize images for web (compress to <200KB each)

---

## 🔧 Advanced Configuration

### Flask Configuration
Edit `app.py` to modify:

```python
# Server port
app.run(host='0.0.0.0', port=5000, debug=True)

# Template/static folder paths
app.Flask(__name__, 
          template_folder='.',
          static_folder='.')
```

### API Integration (Production)
For production deployment, integrate:

- **Email Service**: SendGrid, AWS SES, or SMTP
- **Database**: PostgreSQL, MongoDB for storing submissions
- **Payment**: Stripe for class fees
- **Analytics**: Google Analytics tracking

---

## 📱 Responsive Breakpoints

```css
Mobile:     < 576px   (phones)
Tablet:     576px–768px
Landscape:  768px–992px
Desktop:    > 992px
```

All components adapt seamlessly to screen sizes.

---

## ♿ Accessibility Features

- Semantic HTML5 elements
- Alt text on all images
- ARIA labels on interactive elements
- Keyboard navigation support
- Color contrast ratios meet WCAG AA standards
- Form labels associated with inputs

---

## 🚀 Deployment Options

### Static Hosting (Recommended for HTML-only)
- **GitHub Pages** – Free, simple, supports custom domains
- **Netlify** – Drag-and-drop deployment, continuous integration
- **Vercel** – Optimized for modern web
- **AWS S3** – AWS cloud storage with CloudFront CDN

### Dynamic Hosting (If using Flask)
- **Heroku** – Easy Python app deployment
- **PythonAnywhere** – Python-specific hosting
- **AWS EC2** – Full control, scalable
- **DigitalOcean** – Affordable VPS

### Deployment Steps (Heroku example):
```bash
# Initialize git repo
git init
git add .
git commit -m "Initial commit"

# Create Heroku app
heroku create your-app-name

# Deploy
git push heroku main

# View live
heroku open
```

---

## 📋 Browser Compatibility

Tested and working on:
- ✅ Chrome/Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

---

## 🐛 Troubleshooting

### Flask not starting?
```bash
# Ensure Python 3.8+ is installed
python --version

# Check Flask installation
pip list | findstr flask

# Try full path
"C:\Users\User\AppData\Local\Programs\Python\Python39\python.exe" app.py
```

### Images not loading?
- Check file paths are correct relative to HTML
- Use `images/filename.jpg` (forward slashes)
- Ensure images exist in `/images/` folder

### Styles not applying?
- Clear browser cache (Ctrl+Shift+Delete)
- Check that `css/style.css` path is correct
- Verify CSS file is in the right location

### Form not validating?
- Check browser console for JavaScript errors (F12)
- Verify `js/script.js` is loaded
- Test with a valid email format

---

## 📞 Support

For issues or customization:
1. Check this README
2. Review code comments in HTML/CSS/JS files
3. Consult Bootstrap 5 documentation
4. Test in modern browser console (F12)

---

## 📜 License

This project is created for S.I.T.A – School of Indian Traditional Arts. 
All rights reserved.

---

## 🙏 Credits

- **Framework**: Bootstrap 5
- **Fonts**: Google Fonts
- **Icons**: Unicode symbols
- **Images**: Unsplash
- **Inspiration**: Odisha temple architecture & classical arts

---

## 🎭 Sanskrit Quote

> "यतो हस्तस्ततो दृष्टि, यतो दृष्टिस्ततो मनः"
> 
> Where the hand goes, the eyes follow. Where the eyes go, the mind follows.

---

**Website Version**: 1.0  
**Last Updated**: 2024  
**Status**: Production Ready ✅

For questions or updates, contact: **info@sitaodissi.com**
