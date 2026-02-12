from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.http import JsonResponse

from .models import Resume, JobDescription
from .serializers import ResumeSerializer, JobSerializer

from .services.s3_service import upload_file_to_s3
from .services.resume_parser import extract_text
from .services.bedrock_service import analyze_resume_text
from .services.matching_service import calculate_match_score


class TestAPI(APIView):
    def get(self, request):
        return Response({"message": "API is working!"})


class ResumeUploadAPI(APIView):

    parser_classes = (MultiPartParser, FormParser)

    def post(self, request):

        file = request.FILES.get("file")

        if not file:
            return Response({"error": "No file uploaded"}, status=400)

        filename = file.name

        s3_path = upload_file_to_s3(file, filename)

        text = extract_text(file)

        ai_analysis = analyze_resume_text(text)

        resume = Resume.objects.create(
            file_name=filename,
            s3_path=s3_path,
            extracted_text=text,
            analysis_json=ai_analysis
        )

        return Response({
            "resume": ResumeSerializer(resume).data,
            "analysis": ai_analysis
        })


class JobUploadAPI(APIView):

    def post(self, request):

        title = request.data.get("title")
        description = request.data.get("description")

        job = JobDescription.objects.create(
            title=title,
            description=description
        )

        return Response(JobSerializer(job).data)


class MatchAPI(APIView):

    def post(self, request, *args, **kwargs):
        print("=== DEBUG MATCH API ===")
        
        resume_id = request.data.get("resume_id")
        job_id = request.data.get("job_id")
        
        print(f"DEBUG: resume_id = {resume_id}")
        print(f"DEBUG: job_id = {job_id}")

        resume = Resume.objects.get(id=resume_id)
        job = JobDescription.objects.get(id=job_id)
        
        print(f"DEBUG: resume.analysis_json = {resume.analysis_json}")
        print(f"DEBUG: job.description = {job.description}")

        # Make a copy of analysis to avoid modifying the original
        analysis_copy = resume.analysis_json.copy() if resume.analysis_json else {}
        
        score = calculate_match_score(
            analysis_copy,
            job.description
        )
        
        print(f"DEBUG: calculated score = {score}")
        
        # Extract explanation from the analysis copy
        explanation = analysis_copy.get('score_explanation', [])
        detailed_scores = analysis_copy.get('detailed_scores', {})

        return Response({
            "match_score": score,
            "explanation": explanation,
            "detailed_scores": detailed_scores
        })


def match_latest(request):
    print("=== DEBUG MATCH LATEST ===")
    print(f"Total resumes: {Resume.objects.count()}")
    print(f"Total jobs: {JobDescription.objects.count()}")
    
    latest_resume = Resume.objects.last()
    latest_job = JobDescription.objects.last()
    
    print(f"Latest resume ID: {latest_resume.id if latest_resume else 'None'}")
    print(f"Latest job ID: {latest_job.id if latest_job else 'None'}")
    
    if not latest_resume or not latest_job:
        print("ERROR: No resume or job found")
        return JsonResponse({"error": "No resume or job found"}, status=404)

    print(f"Job description: {latest_job.description}")
    print(f"Resume analysis keys: {list(latest_resume.analysis_json.keys()) if latest_resume.analysis_json else 'None'}")

    score = calculate_match_score(
        latest_resume.analysis_json,
        latest_job.description
    )

    print(f"Calculated score: {score}")
    print("=== END DEBUG ===")
    
    return JsonResponse({"match_score": score})
