from django.shortcuts import render,redirect,HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.http import FileResponse, Http404
import os


# Create your views here.


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        full_message = f"""
        You have a new message from your portfolio website:
        
        Name: {name}
        Email: {email}
        Phone: {number}
        Subject: {subject}
        Message:
        {message}
        """

        try:
            send_mail(
                subject=f"Portfolio Contact: {subject}",
                message=full_message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=['2001saisri@gmail.com'], 
            )
            messages.success(request, " Your message was sent successfully!")
        except Exception as e:
            messages.error(request, f" Error sending message: {e}")

        return redirect('home')

    return render(request, 'home.html')


# def download_cv(request):
#     cv_path = os.path.join(settings.BASE_DIR, 'static', 'cv', 'Fullstack-developer.pdf')
#     if os.path.exists(cv_path):
#         return FileResponse(open(cv_path, 'rb'), as_attachment=True, filename='Fullstack-developer.pdf')
#     else:
#         raise Http404("CV not found")

# myapp/views.py


def download_cv(request):
    # Path to your CV file inside static/cv/
    file_path = os.path.join(settings.BASE_DIR, 'app', 'static', 'cv', 'full_stack_developer.pdf')

    # Check if file exists
    if os.path.exists(file_path):
        # Open file in binary mode
        with open(file_path, 'rb') as fh:
            # Create an HTTP response object with PDF content
            response = HttpResponse(fh.read(), content_type='application/pdf')

            # 🔽 THIS IS THE LINE YOU ASKED ABOUT 🔽
            # This tells the browser: "Download this file instead of displaying it"
            response['Content-Disposition'] = 'attachment; filename="full_stack_developer.pdf"'

            # Return the response to trigger download
            return response
    else:
        raise Http404("CV not found.")


