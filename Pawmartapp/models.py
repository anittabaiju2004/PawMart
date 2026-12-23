from django.db import models

# Create your models here.

#-------------------------------------------
# Model for user registration
#-------------------------------------------
class tbl_register(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=255)
    mobile=models.CharField(max_length=10)
    gender=models.CharField(max_length=10)
    dob=models.DateField()
    address=models.TextField()
    profile_pic=models.ImageField(upload_to='profile_pic/')
    status=models.CharField(max_length=10,default='active')
    role=models.CharField(max_length=10,default='user')
    def __str__(self):
        return self.name

#-------------------------------------------
# Model for admin registration
#-------------------------------------------

class tbl_admin(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)
    phone = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    role = models.CharField(max_length=10, default='admin')

    def __str__(self):
        return self.username


from django.db import models


class tbl_seller(models.Model):

    # Personal Details
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=255)

    # Shop Details
    shop_name = models.CharField(max_length=150)
    shop_number = models.CharField(max_length=50)
    address = models.TextField()
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    # Documents and Images
    profile_image = models.ImageField(upload_to='seller/profile/')
    id_proof = models.FileField(upload_to='seller/id_proofs/')

    # Seller Status
    status = models.CharField(
        max_length=20,
        default='pending',
        choices=[
            ('pending', 'Pending'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
            ('blocked', 'Blocked'),
        ]
    )

    # Date and Time
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.shop_name


class tbl_product(models.Model):

    # Seller Details
    seller = models.ForeignKey(
        tbl_seller,
        on_delete=models.CASCADE,
        related_name='products'
    )

    # Product Details
    product_name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    description = models.TextField()

    # Price Details
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)

    # Product Status
    status = models.CharField(
        max_length=20,
        default='active',
        choices=[
            ('active', 'Active'),
            ('inactive', 'Inactive'),
        ]
    )

    # Date and Time
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name

class tbl_product_image(models.Model):

    # Product Details
    product = models.ForeignKey(
        tbl_product,
        on_delete=models.CASCADE,
        related_name='images'
    )

    # Image Details
    image = models.ImageField(upload_to='products/')

    image_type = models.CharField(
        max_length=20,
        choices=[
            ('front', 'Front View'),
            ('back', 'Back View'),
            ('side', 'Side View'),
            ('other', 'Other View'),
        ],
        default='other'
    )

    is_primary = models.BooleanField(default=False)

    # Date and Time
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.product_name} - {self.image_type}"