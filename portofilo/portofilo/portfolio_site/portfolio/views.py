from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Project, Contact
from .forms import ProjectForm, ContactForm


@login_required
def home(request):
    projects = Project.objects.filter(user=request.user)
    return render(request, 'portfolio/home.html', {'projects': projects})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk, user=request.user)
    return render(request, 'portfolio/project_detail.html', {'project': project})


@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                project = form.save(commit=False)
                project.user = request.user
                # Ensure slides field has a default value if not provided
                if not hasattr(project, 'slides') or project.slides is None:
                    project.slides = ''
                project.save()
                messages.success(request, 'Project created successfully!')
                return redirect('home')
            except Exception as e:
                messages.error(request, f'Error saving project: {str(e)}')
        else:
            # Display form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/add_project.html', {'form': form})


@login_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk, user=request.user)
    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully!')
        return redirect('home')
    # If GET request, redirect to home
    return redirect('home')


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')
    return render(request, 'portfolio/logout.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            
            # Send email to admin
            try:
                subject = f'New Contact Message: {contact.subject}'
                message = f'''You have received a new contact message from your portfolio website.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTACT FORM MESSAGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Name: {contact.name}
Email: {contact.email}
Subject: {contact.subject}
Date: {contact.created_at.strftime("%Y-%m-%d %H:%M:%S")}

Message:
{contact.message}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
You can reply directly to: {contact.email}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This message was sent from your portfolio contact form.
                '''
                
                # Get admin email from settings
                admin_email = getattr(settings, 'ADMIN_EMAIL', None)
                if not admin_email:
                    admin_email = settings.DEFAULT_FROM_EMAIL
                
                # Ensure we have a valid email address
                if not admin_email or admin_email == 'your-email@gmail.com':
                    raise ValueError('Please configure ADMIN_EMAIL in settings.py')
                
                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[admin_email],
                    fail_silently=False,
                )
                
                messages.success(request, 'Thank you for your message! We will get back to you soon.')
            except ValueError as e:
                # Configuration error
                messages.error(request, f'Email configuration error: {str(e)}. Please check your settings.py file.')
            except Exception as e:
                # Email sending error
                messages.warning(request, f'Your message was saved, but there was an error sending the email: {str(e)}. Please check your email settings.')
            
            return redirect('contact')
        else:
            # Display form errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ContactForm()
    
    return render(request, 'portfolio/contact.html', {'form': form})
