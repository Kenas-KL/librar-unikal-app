from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Borrowing, Resource, StudentProfile


def student_login(request):
    if request.method == 'POST':
        registration_number = request.POST.get('registration_number')
        password = request.POST.get('password')

        # 1. Vérifier si le matricule existe
        try:
            profile = StudentProfile.objects.get(registration_number=registration_number)
            user = authenticate(request, username=profile.user.username, password=password)
            
            if user is not None:
                # 2. Connexion réussie
                login(request, user)
                
                # 3. Logique de session unique (Enregistrement de la clé actuelle)
                profile.current_session_key = request.session.session_key
                profile.save()
                
                return redirect('student_dashboard') # Remplace par ta vue de catalogue
            else:
                messages.error(request, "Mot de passe incorrect.")
        except StudentProfile.DoesNotExist:
            messages.error(request, "Ce numéro de matricule n'existe pas.")

    return render(request, 'login_student.html')





def user_logout(request):
    logout(request)
    return redirect('home')



def index(request):
    return render(request, 'index.html')

def help_(request):
    return render(request, "help.html")



@login_required
def student_dashboard(request):
    resources = Resource.objects.all().order_by('-created_at')
    borrowings = Borrowing.objects.filter(student=request.user.profile, is_returned=False)
    return render(request, 'student_dashboard.html', {
        'resources': resources,
        'borrowings': borrowings
    })

def books_resources(request):
    resources =  Resource.objects.filter(category='book')
    return render(
        request,'partials/books_partial.html', {
            'resources':resources
        }
    )


def memories_resources(request):
    resources =  Resource.objects.filter(category='thesis')
    return render(
        request,'partials/memories_partial.html', {
            'resources':resources
        }
    )



def courses_resources(request):
    resources =  Resource.objects.filter(category='course')
    return render(
        request,'partials/courses_partial.html', {
            'resources':resources
        }
    )

def all_resources(request):
    resources =  Resource.objects.all()
    return render(
        request,'partials/all_resources_partial.html', {
            'resources':resources
        }
    )

def search_resources(request):
    query = request.GET.get('q', '').strip()
    
    if query:
        resources = Resource.objects.filter(title__icontains=query) # Recherche insensible à la casse
    else:
        resources = Resource.objects.all()

    context = {'resources': resources}

    # Si la requête vient d'HTMX, on renvoie UNIQUEMENT le partial
    if request.headers.get('HX-Request'):
        return render(request, 'partials/resources_list_results.html', context)
        
