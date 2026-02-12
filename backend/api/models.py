from django.db import models

class Resume(models.Model):
    file_name = models.CharField(max_length=255)
    s3_path = models.CharField(max_length=500)
    extracted_text = models.TextField(blank=True, null=True)
    analysis_json = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class JobDescription(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class MatchResult(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    job = models.ForeignKey(JobDescription, on_delete=models.CASCADE)
    score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
