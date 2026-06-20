from django.contrib import admin
from job_qwick.models import JobSeeker, Department, Job, JobGiver, Company, profile

admin.site.register(JobSeeker)
admin.site.register(Department)
admin.site.register(Job)
admin.site.register(JobGiver)
admin.site.register(Company)
admin.site.register(profile)