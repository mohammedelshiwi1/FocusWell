from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('recovery-plan/', views.recovery_plan, name='recovery_plan'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add-post/', views.add_post, name='add_post'),
    path('add-comment/', views.add_comment, name='add_comment'),
]
