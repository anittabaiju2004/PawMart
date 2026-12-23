from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password,make_password
from .models import *
from django.core.mail import send_mail
from django.conf import settings
from datetime import date
import re
# Create your views here.

#Index page view
def index(request):
    return render(request,'index.html')

# About page view
def about(request):
    return render(request, 'about.html')

#Register page view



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

#Register page for seller view
def seller_register(request):

    if request.method == 'POST':

        # Personal Details
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Shop Details
        shop_name = request.POST.get('shop_name')
        shop_number = request.POST.get('shop_number')
        address = request.POST.get('address')
        city = request.POST.get('city')
        district = request.POST.get('district')
        pincode = request.POST.get('pincode')

        # Files
        profile_image = request.FILES.get('profile_image')
        id_proof = request.FILES.get('id_proof')

        # Name Validation
        if not name or not name.strip():
            messages.error(request, "Name is required.")

        # Email Validation
        elif not email:
            messages.error(request, "Email is required.")

        elif tbl_seller.objects.filter(email__iexact=email).exists():
            messages.error(request, "Email already exists.")

        # Phone Validation
        elif not phone or not phone.isdigit() or len(phone) != 10:
            messages.error(request, "Enter a valid 10-digit phone number.")

        # Password Validation
        elif not password or len(password) < 8:
            messages.error(request, "Password must contain at least 8 characters.")

        elif password != confirm_password:
            messages.error(request, "Passwords do not match.")

        # Shop Name Validation
        elif not shop_name or not shop_name.strip():
            messages.error(request, "Shop name is required.")

        # Shop Number Validation
        elif not shop_number:
            messages.error(request, "Shop number is required.")

        # Address Validation
        elif not address or not address.strip():
            messages.error(request, "Address is required.")

        # City Validation
        elif not city:
            messages.error(request, "City is required.")

        # District Validation
        elif not district:
            messages.error(request, "District is required.")

        # Pincode Validation
        elif not pincode or not pincode.isdigit() or len(pincode) != 6:
            messages.error(request, "Enter a valid 6-digit pincode.")

        # Profile Image Validation
        elif not profile_image:
            messages.error(request, "Profile image is required.")

        # ID Proof Validation
        elif not id_proof:
            messages.error(request, "ID proof is required.")

        else:

            # File Extension Validation
            allowed_images = ['jpg', 'jpeg', 'png']
            allowed_documents = ['pdf', 'jpg', 'jpeg', 'png']

            image_ext = profile_image.name.split('.')[-1].lower()
            id_ext = id_proof.name.split('.')[-1].lower()

            if image_ext not in allowed_images:
                messages.error(request, "Upload JPG, JPEG or PNG profile image.")

            elif id_ext not in allowed_documents:
                messages.error(request, "Upload ID proof in PDF, JPG, JPEG or PNG format.")

            else:

                # Save Seller Details
                seller = tbl_seller.objects.create(
                    name=name,
                    email=email,
                    phone=phone,
                    password=make_password(password),
                    shop_name=shop_name,
                    shop_number=shop_number,
                    address=address,
                    city=city,
                    district=district,
                    pincode=pincode,
                    profile_image=profile_image,
                    id_proof=id_proof,
                    status='pending'
                )

                messages.success(
                    request,
                    "Seller registration successful! Please wait for admin approval."
                )

                return redirect('seller_register')

    return render(request, 'seller_register.html')

#Login View

# Login View
def login(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        # 1. Check Admin Table
        admin = tbl_admin.objects.filter(email__iexact=email).first()

        if admin:

            if check_password(password, admin.password):

                request.session['admin_id'] = admin.id
                request.session['admin_name'] = admin.name
                request.session['role'] = 'admin'

                return redirect('dashboard')

            else:
                messages.error(request, "Invalid password.")

        else:

            # 2. Check User Table
            user = tbl_register.objects.filter(email__iexact=email).first()

            if user:

                if check_password(password, user.password):

                    if user.status == 'active':

                        request.session['user_id'] = user.id
                        request.session['user_name'] = user.name
                        request.session['role'] = 'user'

                        return redirect('dashboard')

                    else:
                        messages.error(request, "Your account is inactive.")

                else:
                    messages.error(request, "Invalid password.")

            else:

                # 3. Check Seller Table
                seller = tbl_seller.objects.filter(email__iexact=email).first()

                if seller:

                    if check_password(password, seller.password):

                        if seller.status == 'approved':

                            request.session['seller_id'] = seller.id
                            request.session['seller_name'] = seller.name
                            request.session['role'] = 'seller'

                            return redirect('dashboard')

                        elif seller.status == 'pending':

                            messages.error(
                                request,
                                "Your account is pending approval."
                            )

                        elif seller.status == 'rejected':

                            messages.error(
                                request,
                                "Your seller registration has been rejected."
                            )

                        elif seller.status == 'blocked':

                            messages.error(
                                request,
                                "Your seller account has been blocked."
                            )

                    else:
                        messages.error(request, "Invalid password.")

                else:
                    messages.error(request, "Email does not exist.")

    return render(request, 'login.html')

#Dashboard view

def dashboard(request):

    role = request.session.get('role')

    if role == 'admin' and 'admin_id' in request.session:
        return render(request, 'admin/admin_index.html')

    elif role == 'user' and 'user_id' in request.session:
        return render(request, 'user/user_index.html')
    
    elif role == 'seller' and 'seller_id' in request.session:
        return render(request, 'seller/seller_index.html')

    else:
        return redirect('login')


#Logout view
def logout(request):
    request.session.flush()
    return redirect('login')

def pending_sellers(request):

    # Check admin login
    if request.session.get('role') != 'admin':
        return redirect('login')

    # Get all pending sellers
    sellers = tbl_seller.objects.filter(status='pending').order_by('-created_at')

    return render(request, 'admin/pending_sellers.html', {
        'sellers': sellers
    })
from django.views.decorators.http import require_POST
@require_POST
def approve_seller(request, id):

    if request.session.get('role') != 'admin':
        return redirect('login')

    seller = get_object_or_404(tbl_seller, id=id)

    seller.status = 'approved'
    seller.save()

    messages.success(request, 'Seller approved successfully!')

    return redirect('pending_sellers')

@require_POST
def reject_seller(request, id):

    if request.session.get('role') != 'admin':
        return redirect('login')

    seller = get_object_or_404(tbl_seller, id=id)

    seller.status = 'rejected'
    seller.save()

    messages.warning(request, 'Seller rejected successfully!')

    return redirect('pending_sellers')


def approved_sellers(request):

    # Check admin login
    if request.session.get('role') != 'admin':
        return redirect('login')

    # Get all approved sellers
    sellers = tbl_seller.objects.filter(status='approved').order_by('-created_at')

    return render(request, 'admin/approved_sellers.html', {
        'sellers': sellers
    })

def rejected_sellers(request):

    # Check admin login
    if request.session.get('role') != 'admin':
        return redirect('login')

    # Get all rejected sellers
    sellers = tbl_seller.objects.filter(status='rejected').order_by('-created_at')

    return render(request, 'admin/rejected_sellers.html', {
        'sellers': sellers
    })