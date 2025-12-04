# Email Configuration Guide

This guide will help you configure email sending for the contact form.

## Gmail Setup (Recommended)

### Step 1: Enable 2-Step Verification
1. Go to your Google Account: https://myaccount.google.com/
2. Click on **Security**
3. Under "Signing in to Google", enable **2-Step Verification**

### Step 2: Generate App Password
1. Go back to **Security** settings
2. Under "Signing in to Google", click on **App passwords**
3. Select **Mail** as the app
4. Select **Other (Custom name)** as the device
5. Enter "Portfolio Contact Form" as the name
6. Click **Generate**
7. **Copy the 16-character password** (you'll need this)

### Step 3: Update settings.py
Open `portfolio_site/settings.py` and update these lines:

```python
EMAIL_HOST_USER = 'your-actual-email@gmail.com'  # Your Gmail address
EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'  # The 16-character app password (remove spaces)
ADMIN_EMAIL = 'your-actual-email@gmail.com'  # Where to receive contact messages
```

**Important:** 
- Use the **App Password**, NOT your regular Gmail password
- Remove spaces from the app password when pasting

## Other Email Providers

### Outlook/Hotmail
```python
EMAIL_HOST = 'smtp.office365.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@outlook.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

### Yahoo Mail
```python
EMAIL_HOST = 'smtp.mail.yahoo.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@yahoo.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # Generate from Yahoo Account Security
```

### Custom SMTP Server
```python
EMAIL_HOST = 'smtp.yourdomain.com'  # Your SMTP server
EMAIL_PORT = 587  # Usually 587 for TLS, 465 for SSL
EMAIL_USE_TLS = True  # Use False if using SSL on port 465
EMAIL_USE_SSL = False  # Set to True if using SSL
EMAIL_HOST_USER = 'your-email@yourdomain.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

## Testing Email Configuration

### Option 1: Test via Contact Form
1. Fill out the contact form on your website
2. Submit the form
3. Check your email inbox (and spam folder)

### Option 2: Use Django Shell
```bash
python manage.py shell
```

Then run:
```python
from django.core.mail import send_mail
from django.conf import settings

send_mail(
    subject='Test Email',
    message='This is a test email from your portfolio.',
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=[settings.ADMIN_EMAIL],
    fail_silently=False,
)
```

## Troubleshooting

### Error: "Authentication failed"
- Make sure you're using an **App Password** for Gmail, not your regular password
- Verify 2-Step Verification is enabled
- Check that EMAIL_HOST_USER matches the account that generated the app password

### Error: "Connection refused" or "Timeout"
- Check your firewall settings
- Verify EMAIL_HOST and EMAIL_PORT are correct
- Some networks block SMTP ports - try a different network

### Emails going to spam
- Make sure DEFAULT_FROM_EMAIL matches EMAIL_HOST_USER
- Consider using a custom domain email address
- Add SPF and DKIM records to your domain

### For Development/Testing
If you want to see emails in console instead of sending (for testing):
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

## Security Notes

⚠️ **Never commit your email password to version control!**

Consider using environment variables:
```python
import os
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
```

Then set them in your environment or use a `.env` file (with python-decouple or django-environ).


