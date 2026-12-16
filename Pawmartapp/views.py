from django.shortcuts import render

# Create your views here.

#Index page view
def index(request):
    return render(request,'index.html')

# About page view
def about(request):
    return render(request, 'about.html')

#Register page view
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.hashers import make_password
from datetime import date
from .models import tbl_register


def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        mobile = request.POST.get('mobile')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        address = request.POST.get('address')
        profile_pic = request.FILES.get('profile_pic')

        # Name validation
        if not name or not name.strip():
            messages.error(request, "Name is required.")

        # Email validation
        elif not email:
            messages.error(request, "Email is required.")

        elif tbl_register.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")

        # Password validation
        elif len(password) < 8:
            messages.error(request, "Password must contain at least 8 characters.")

        elif password != confirm_password:
            messages.error(request, "Passwords do not match.")

        # Mobile validation
        elif not mobile.isdigit() or len(mobile) != 10:
            messages.error(request, "Enter a valid 10-digit mobile number.")

        # Gender validation
        elif gender not in ['Male', 'Female', 'Other']:
            messages.error(request, "Please select a valid gender.")

        # DOB validation
        elif not dob:
            messages.error(request, "Date of birth is required.")

        else:
            try:
                dob = date.fromisoformat(dob)

                if dob >= date.today():
                    messages.error(request, "Date of birth must be in the past.")

                elif not address:
                    messages.error(request, "Address is required.")

                elif not profile_pic:
                    messages.error(request, "Profile picture is required.")

                else:

                    # Save registration details
                    user = tbl_register.objects.create(
                        name=name,
                        email=email,
                        password=make_password(password),
                        mobile=mobile,
                        gender=gender,
                        dob=dob,
                        address=address,
                        profile_pic=profile_pic,
                        status='active',
                        role='user'
                    )

                    # Welcome email
                    subject = "Welcome to PawMart!"

                    message = f"""
                    Hello {name},

                    Welcome to PawMart!

                    Thank you for registering with us.
                    Your account has been successfully created.

                    We are happy to have you as part of our
                    PawMart community.

                    Happy Shopping!

                    Regards,
                    Team PawMart
                    """

                    html_message = f"""
                    <html>
                    <body>
                        <h2><b>Welcome to PawMart</b></h2>

                        <p>Hello <b>{name}</b>,</p>

                        <p>
                            Thank you for registering with PawMart!
                            Your account has been successfully created.
                        </p>

                        <p>
                            We are happy to have you as part of our
                            PawMart community.
                        </p>

                        <p>Happy Shopping!</p>

                        <br>

                        <p>
                            Regards,<br>
                            <b>Team PawMart</b>
                        </p>
                    </body>
                    </html>
                    """

                    try:
                        send_mail(
                            subject,
                            message,
                            settings.EMAIL_HOST_USER,
                            [email],
                            html_message=html_message,
                            fail_silently=False
                        )

                        messages.success(
                            request,
                            "Registration successful! Welcome email sent."
                        )

                    except Exception:
                        messages.warning(
                            request,
                            "Registration successful, but email could not be sent."
                        )

                    return redirect('register')

            except ValueError:
                messages.error(request, "Invalid date of birth.")

    return render(request, 'register.html')
