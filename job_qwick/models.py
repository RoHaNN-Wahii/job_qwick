from django.db import models
from django.contrib.auth.models import User


# ── Job Seeker ────────────────────────────────────────────────
class JobSeeker(models.Model):
    first_name    = models.CharField(max_length=50)
    last_name     = models.CharField(max_length=50)
    age           = models.PositiveIntegerField(null=True, blank=True)
    qualification = models.CharField(max_length=100, blank=True)
    experience    = models.CharField(max_length=50, blank=True)
    salary        = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    mobile_no     = models.CharField(max_length=15, blank=True)
    address       = models.CharField(max_length=200, blank=True)
    dob           = models.DateField(null=True, blank=True)
    job_id        = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# ── Department ────────────────────────────────────────────────
class Department(models.Model):
    dept_id    = models.CharField(max_length=50)
    name       = models.CharField(max_length=100)
    experience = models.CharField(max_length=50, blank=True)
    emp_size   = models.PositiveIntegerField(null=True, blank=True)
    manager    = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


# ── Job ───────────────────────────────────────────────────────
class Job(models.Model):
    JOB_TYPES = [
        ('full_time',  'Full-Time'),
        ('part_time',  'Part-Time'),
        ('remote',     'Remote'),
        ('contract',   'Contract'),
        ('internship', 'Internship'),
    ]

    # Existing fields
    job_id        = models.CharField(max_length=50, unique=True)
    name          = models.CharField(max_length=100)
    type          = models.CharField(max_length=20, choices=JOB_TYPES, default='full_time')
    location      = models.CharField(max_length=100, blank=True)
    qualification = models.CharField(max_length=200, blank=True)
    skills        = models.CharField(max_length=300, blank=True)
    emp_size      = models.PositiveIntegerField(null=True, blank=True)

    # New aggregator fields
    company = models.ForeignKey(
        'Company',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='jobs'
    )
    description     = models.TextField(blank=True)
    salary_display  = models.CharField(max_length=100, blank=True)
    source_name     = models.CharField(max_length=100, blank=True)
    source_url      = models.URLField(blank=True)
    apply_url       = models.URLField(blank=True)
    external_job_id = models.CharField(max_length=100, blank=True)
    posted_date     = models.DateField(null=True, blank=True)
    expiry_date     = models.DateField(null=True, blank=True)
    is_active       = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# ── Job Giver (Employer / Recruiter) ─────────────────────────
class JobGiver(models.Model):
    job_giver_id = models.CharField(max_length=50)
    name         = models.CharField(max_length=100)
    post         = models.CharField(max_length=100, blank=True)
    salary       = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    email        = models.EmailField(unique=True)
    experience   = models.CharField(max_length=50, blank=True)
    skills       = models.CharField(max_length=300, blank=True)

    def __str__(self):
        return self.name


# ── Company ───────────────────────────────────────────────────
class Company(models.Model):
    company_id   = models.CharField(max_length=50)
    company_name = models.CharField(max_length=200)
    location     = models.CharField(max_length=100, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name


# ── User Profile ──────────────────────────────────────────────
class profile(models.Model):
    user          = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name     = models.CharField(max_length=200, blank=True)
    job_title     = models.CharField(max_length=200, blank=True)
    qualification = models.CharField(max_length=200, blank=True)
    job_level     = models.CharField(max_length=200, blank=True)
    ideal_role    = models.TextField(blank=True)
    skills        = models.CharField(max_length=500, blank=True)
    profile_pic   = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    cv_file       = models.FileField(upload_to='cv_files/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"