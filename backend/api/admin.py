from django.contrib import admin
from .models import Resume, JobDescription, MatchResult

admin.site.register(Resume)
admin.site.register(JobDescription)
admin.site.register(MatchResult)
