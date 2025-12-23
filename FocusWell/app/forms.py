from django import forms
from .models import post, comment, Problem

class PostForm(forms.ModelForm):
    class Meta:
        model = post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'عنوان المقالة'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'محتوى المقالة',
                'rows': 5
            })
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = comment
        fields = ['content', 'post']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'اكتب تعليقك هنا...',
                'rows': 3
            }),
            'post': forms.Select(attrs={
                'class': 'form-control'
            })
        }

class PredictionForm(forms.Form):
    age = forms.IntegerField(label='العمر', min_value=1, max_value=100, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='أدخل عمرك بالسنوات (مثال: 20)')
    gender = forms.ChoiceField(label='الجنس', choices=[('Male', 'ذكر'), ('Female', 'أنثى')], widget=forms.Select(attrs={'class': 'form-control'}), help_text='اختر جنسك')
    daily_usage_hours = forms.FloatField(label='ساعات الاستخدام اليومي', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='عدد الساعات التي تقضيها يومياً على الهاتف (مثال: 4.5)')
    sleep_hours = forms.FloatField(label='ساعات النوم', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='متوسط ساعات النوم يومياً (مثال: 7.5)')
    academic_performance = forms.FloatField(label='الأداء الأكاديمي (0-100)', min_value=0, max_value=100, widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='درجة أدائك الأكاديمي كنسبة مئوية (مثال: 85.5)')
    social_interactions = forms.IntegerField(label='التفاعلات الاجتماعية', widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='عدد الأشخاص الذين تتفاعل معهم يومياً (مثال: 10)')
    exercise_hours = forms.FloatField(label='ساعات الرياضة', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='عدد الساعات التي تمارس فيها الرياضة أسبوعياً (مثال: 3.0)')
    anxiety_level = forms.IntegerField(label='مستوى القلق (1-10)', min_value=1, max_value=10, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='قيم مستوى قلقك من 1 (منخفض) إلى 10 (عالي)')
    depression_level = forms.IntegerField(label='مستوى الاكتئاب (1-10)', min_value=1, max_value=10, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='قيم مستوى اكتئابك من 1 (منخفض) إلى 10 (عالي)')
    self_esteem = forms.IntegerField(label='الثقة بالنفس (1-10)', min_value=1, max_value=10, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='قيم ثقتك بنفسك من 1 (منخفضة) إلى 10 (عالية)')
    parental_control = forms.IntegerField(label='الرقابة الأبوية (1-10)', min_value=1, max_value=10, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='قيم مدى رقابة والديك على استخدامك للهاتف من 1 (منخفضة) إلى 10 (عالية)')
    screen_time_before_bed = forms.FloatField(label='وقت الشاشة قبل النوم (ساعات)', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='عدد الساعات التي تقضيها على الشاشة قبل النوم (مثال: 1.0)')
    phone_checks_per_day = forms.IntegerField(label='عدد مرات التحقق من الهاتف يومياً', widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='كم مرة تتحقق من هاتفك يومياً (مثال: 50)')
    apps_used_daily = forms.IntegerField(label='عدد التطبيقات المستخدمة يومياً', widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='عدد التطبيقات المختلفة التي تستخدمها يومياً (مثال: 15)')
    time_on_social_media = forms.FloatField(label='الوقت على وسائل التواصل (ساعات)', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='الوقت اليومي المقضي على وسائل التواصل الاجتماعي (مثال: 2.5)')
    time_on_gaming = forms.FloatField(label='الوقت على الألعاب (ساعات)', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='الوقت اليومي المقضي على الألعاب (مثال: 1.0)')
    time_on_education = forms.FloatField(label='الوقت على التعليم (ساعات)', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='الوقت اليومي المقضي على التطبيقات التعليمية (مثال: 1.5)')
    phone_usage_purpose = forms.ChoiceField(label='غرض استخدام الهاتف', choices=[('Entertainment', 'ترفيه'), ('Education', 'تعليم'), ('Social', 'اجتماعي'), ('Work', 'عمل'), ('Other', 'أخرى')], widget=forms.Select(attrs={'class': 'form-control'}), help_text='الغرض الرئيسي لاستخدام الهاتف')
    family_communication = forms.IntegerField(label='التواصل العائلي (1-10)', min_value=1, max_value=10, widget=forms.NumberInput(attrs={'class': 'form-control'}), help_text='قيم مدى تواصلك مع عائلتك من 1 (منخفض) إلى 10 (عالي)')
    weekend_usage_hours = forms.FloatField(label='ساعات الاستخدام في عطلة نهاية الأسبوع', widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}), help_text='متوسط ساعات الاستخدام في عطلة نهاية الأسبوع (مثال: 6.0)')

class RecoveryPlanForm(forms.Form):
    email = forms.EmailField(label='البريد الإلكتروني', widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'أدخل بريدك الإلكتروني'}))
    problem = forms.ModelChoiceField(queryset=Problem.objects.all(), label='اختر المشكلة', widget=forms.Select(attrs={'class': 'form-control'}))