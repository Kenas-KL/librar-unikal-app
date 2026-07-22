from django.conf.urls.static import static
from django.conf import settings
from django.urls import path
from .views import index, help_,  user_logout, student_login, student_dashboard, all_resources, books_resources, memories_resources, courses_resources, search_resources



urlpatterns = [
    path('', index, name="home"),
    path('help/', help_, name="help"),
    path('user_logout/', user_logout, name="logout"),
    path('login/student/', student_login, name="student_login"),
    path('dashboard/student/', student_dashboard, name="student_dashboard" ),
    path('dashboard/student/all_resources/', all_resources, name='all_resources'),
    path('dashboard/student/courses_resources/', courses_resources, name='courses_resources'),
    path('dashboard/student/books_resources/', books_resources, name='books_resources'),
    path('dashboard/student/memories_resources/', memories_resources, name="memories_resources"),
    path('search/', search_resources, name='search_resources'),
] + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)


