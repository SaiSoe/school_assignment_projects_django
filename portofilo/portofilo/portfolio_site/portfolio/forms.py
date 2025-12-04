from django import forms
from django.core.exceptions import ValidationError
from .models import Project, Profile, Contact


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'subtitle', 'description', 'image', 'live_url', 'source_url']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter project title'
            }),
            'subtitle': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter project subtitle (optional)'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 5,
                'placeholder': 'Enter project description'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-input',
                'accept': 'image/*'
            }),
            'live_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://example.com (optional)'
            }),
            'source_url': forms.URLInput(attrs={
                'class': 'form-input',
                'placeholder': 'https://github.com/... (optional)'
            }),
        }
    
    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            # Check file size (10MB limit)
            if image.size > 10 * 1024 * 1024:
                raise ValidationError('Image file too large (maximum size is 10MB).')
            
            # Check file extension
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
            if not any(image.name.lower().endswith(ext) for ext in valid_extensions):
                raise ValidationError('Invalid image format. Please upload a JPG, PNG, GIF, BMP, or WEBP file.')
            
            # Try to verify it's actually an image
            try:
                from PIL import Image
                # Open and verify the image
                img = Image.open(image)
                img.verify()
                # Reopen the image since verify() closes it
                image.seek(0)
                img = Image.open(image)
                img.load()  # Load the image to ensure it's valid
                image.seek(0)  # Reset file pointer
            except Exception as e:
                raise ValidationError(f'Invalid image file. Please ensure the file is a valid image: {str(e)}')
        
        return image


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['introduction']
        widgets = {
            'introduction': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 8,
                'placeholder': 'Write about yourself, your skills, experience, and what you do...'
            }),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'your.email@example.com'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Message subject'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 6,
                'placeholder': 'Your message...'
            }),
        }


