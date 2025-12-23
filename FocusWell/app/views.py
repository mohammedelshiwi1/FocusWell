from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import post, comment, Problem
from .forms import PostForm, CommentForm, PredictionForm, RecoveryPlanForm

# Create your views here.

def recovery_plan(request):
    if request.method == 'POST':
        form = RecoveryPlanForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            problem = form.cleaned_data['problem']
            # Generate PDF
            from reportlab.pdfgen import canvas
            from reportlab.lib.pagesizes import letter
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.units import inch
            from reportlab.lib.colors import HexColor
            from django.http import HttpResponse
            from io import BytesIO

            buffer = BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=letter)
            styles = getSampleStyleSheet()

            # Custom styles
            title_style = ParagraphStyle(
                'Title',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=HexColor('#c1121f'),  # Red from site
                spaceAfter=20,
                alignment=1  # Center
            )

            header_style = ParagraphStyle(
                'Header',
                parent=styles['Normal'],
                fontSize=14,
                textColor=HexColor('#669bbc'),  # Blue from site
                spaceAfter=10,
                bold=True
            )

            body_style = ParagraphStyle(
                'Body',
                parent=styles['Normal'],
                fontSize=12,
                textColor=HexColor('#fdf0d5'),  # Light text
                spaceAfter=6
            )

            # Background color (dark)
            doc.pagesize = letter
            story = []

            # Get data
            title = problem.title_en or problem.title
            desc = problem.description_en or problem.description
            sols = problem.solutions_en or problem.solutions

            # Title
            story.append(Paragraph(f"Recovery Plan for: {title}", title_style))
            story.append(Spacer(1, 0.25*inch))

            # Email
            story.append(Paragraph(f"Email: {email}", header_style))
            story.append(Spacer(1, 0.1*inch))

            # Description
            story.append(Paragraph("Problem Description:", header_style))
            for line in desc.split('\n'):
                story.append(Paragraph(line, body_style))
            story.append(Spacer(1, 0.2*inch))

            # Solutions
            story.append(Paragraph("Solutions:", header_style))
            for line in sols.split('\n'):
                if line.strip():
                    story.append(Paragraph(line, body_style))

            # Build PDF with background
            def add_background(canvas, doc):
                canvas.saveState()
                canvas.setFillColor(HexColor('#0a0e27'))  # Dark background
                canvas.rect(0, 0, letter[0], letter[1], fill=1)
                canvas.restoreState()

            doc.build(story, onFirstPage=add_background, onLaterPages=add_background)

            buffer.seek(0)
            response = HttpResponse(buffer, content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="recovery_plan_{problem.title}.pdf"'
            return response
    else:
        form = RecoveryPlanForm()
    return render(request, 'recovery_plan.html', {'form': form})

def home(request):
    posts = post.objects.all().order_by('-created_at')
    comments = comment.objects.all().order_by('-created_at')[:10]  # Show latest 10 comments
    
    prediction_form = PredictionForm()
    prediction = None
    
    if request.method == 'POST' and 'predict' in request.POST:
        prediction_form = PredictionForm(request.POST)
        if prediction_form.is_valid():
            data = prediction_form.cleaned_data
            import joblib
            import pandas as pd
            model = joblib.load('addiction_model.pkl')
            ct = joblib.load('column_transformer.pkl')
            gender_encoder = joblib.load('gender_encoder.pkl')
            input_data = {
                'Age': data['age'],
                'Gender': gender_encoder.transform([data['gender']])[0],
                'Daily_Usage_Hours': data['daily_usage_hours'],
                'Sleep_Hours': data['sleep_hours'],
                'Academic_Performance': data['academic_performance'],
                'Social_Interactions': data['social_interactions'],
                'Exercise_Hours': data['exercise_hours'],
                'Anxiety_Level': data['anxiety_level'],
                'Depression_Level': data['depression_level'],
                'Self_Esteem': data['self_esteem'],
                'Parental_Control': data['parental_control'],
                'Screen_Time_Before_Bed': data['screen_time_before_bed'],
                'Phone_Checks_Per_Day': data['phone_checks_per_day'],
                'Apps_Used_Daily': data['apps_used_daily'],
                'Time_on_Social_Media': data['time_on_social_media'],
                'Time_on_Gaming': data['time_on_gaming'],
                'Time_on_Education': data['time_on_education'],
                'Phone_Usage_Purpose': data['phone_usage_purpose'],
                'Family_Communication': data['family_communication'],
                'Weekend_Usage_Hours': data['weekend_usage_hours']
            }
            input_df = pd.DataFrame([input_data])
            input_transformed = ct.transform(input_df)
            prediction = model.predict(input_transformed)[0]
    
    context = {
        'posts': posts,
        'comments': comments,
        'prediction_form': prediction_form,
        'prediction': prediction,
    }
    
    if request.user.is_authenticated:
        context['comment_form'] = CommentForm()
        if request.user.is_superuser:
            context['post_form'] = PostForm()
    
    return render(request, 'home.html', context)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')  # Redirect to login or home
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')  # Assuming you have a home view
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def add_post(request):
    if not request.user.is_superuser:
        messages.error(request, 'ليس لديك صلاحية لإضافة مقالات')
        return redirect('home')
    
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إضافة المقالة بنجاح')
            return redirect('home')
    else:
        form = PostForm()
    
    return render(request, 'add_post.html', {'form': form})

@login_required
def add_comment(request):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_obj = form.save(commit=False)
            comment_obj.user = request.user
            comment_obj.save()
            messages.success(request, 'تم إضافة التعليق بنجاح')
            return redirect('home')
    else:
        form = CommentForm()
    
    return redirect('home')
