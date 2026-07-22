from unfold.admin import ModelAdmin
from django.contrib import admin
from .models import StudentProfile, Borrowing, Resource

# Personnalisation de l'entête de l'administration

@admin.register(StudentProfile)
class AdminStudentProfile(ModelAdmin):
    list_display = [
        'registration_number', 
        'user', 
        'has_paid_fees',
        'current_session_key_status'
    ]
    list_filter = ['has_paid_fees']
    search_fields = ['registration_number', 'user__username', 'user__last_name']
    list_editable = ['has_paid_fees'] # Permet de valider les paiements directement depuis la liste

    def current_session_key_status(self, obj):
        return "Connecté" if obj.current_session_key else "Déconnecté"
    current_session_key_status.short_description = "Statut Session"



@admin.register(Borrowing)
class AdminBorrowing(ModelAdmin):
    list_display = [
        'student',
        'resource',
        'borrowed_at',
        'due_date',
        'is_returned',
    ]
    list_filter = ['is_returned', 'borrowed_at']
    search_fields = ['student__registration_number', 'resource__title']
    list_editable = ['is_returned']
    date_hierarchy = 'borrowed_at' # Ajoute une navigation par date en haut de page


@admin.register(Resource)
class AdminResource(ModelAdmin):
    list_display = [
        'title',
        'category', # On ajoute la catégorie (Livre/Mémoire)
        'resource_type',
        'author',
        'stock_quantity',
    ]
    list_filter = ['category', 'resource_type']
    search_fields = ['title', 'author', 'isbn']
    
    # Organisation des champs dans le formulaire d'ajout
    fieldsets = (
        ("Information de base", {
            'fields': ('title', 'author', 'category', 'resource_type', 'description')
        }),
        ("Détails Physiques", {
            'fields': ('isbn', 'stock_quantity'),
        }),
        ("Détails Numériques", {
            'fields': ('digital_file',),
        }),
    )

# admin.site.register(StudentProfile, AdminStudentProfile)
# admin.site.register(Resource, AdminResource)
# admin.site.register(Borrowing, AdminBorrowing)