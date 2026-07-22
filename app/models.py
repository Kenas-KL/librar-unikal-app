from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name="Utilisateur")
    registration_number = models.CharField(max_length=50, unique=True, verbose_name="Numéro de Matricule", editable=False)
    has_paid_fees = models.BooleanField(default=False, verbose_name="Frais payés")
    current_session_key = models.CharField(max_length=255, null=True, blank=True, verbose_name="Clé de session actuelle")

    class Meta:
        verbose_name = "Profil Étudiant"
        verbose_name_plural = "Profils Étudiants"

    def __str__(self):
        return f"{self.user.username} - {self.registration_number}"



class Resource(models.Model):
    RESOURCE_TYPES = (
        ('physical', 'Livre Physique'),
        ('digital', 'Numérique (PDF/Cours)'),
    )
    
    CATEGORY_TYPES = (
        ('book', 'Livre'),
        ('thesis', 'Mémoire / Thèse'),
        ('course', 'Support de Cours'),
    )

    title = models.CharField(max_length=255, verbose_name="Titre")
    author = models.CharField(max_length=255, verbose_name="Auteur")
    description = models.TextField(blank=True, verbose_name="Description")
    
    category = models.CharField(
        max_length=20, 
        choices=CATEGORY_TYPES, 
        default='book', 
        verbose_name="Catégorie"
    )
    
    resource_type = models.CharField(
        max_length=10, 
        choices=RESOURCE_TYPES, 
        verbose_name="Type de ressource"
    )
    
    # Spécifique au physique
    isbn = models.CharField(max_length=20, blank=True, null=True, verbose_name="ISBN")
    stock_quantity = models.PositiveIntegerField(default=0, verbose_name="Quantité en stock")
    
    # Spécifique au numérique
    digital_file = models.FileField(
        upload_to='library/digital/', 
        blank=True, 
        null=True, 
        verbose_name="Fichier numérique"
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'ajout")

    class Meta:
        verbose_name = "Ressource"
        verbose_name_plural = "Ressources"

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"
    
    

class Borrowing(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, verbose_name="Étudiant")
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE, verbose_name="Ressource")
    borrowed_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'emprunt")
    due_date = models.DateField(null=True, blank=True, verbose_name="Date de retour prévue")
    is_returned = models.BooleanField(default=False, verbose_name="Retourné")

    class Meta:
        verbose_name = "Emprunt"
        verbose_name_plural = "Emprunts"

    def __str__(self):
        return f"{self.student.registration_number} - {self.resource.title}"
    

