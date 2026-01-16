from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.contrib.auth.models import User
from .models import Profile, Class, Student, Photo, Discussion, Channel, Message, MessageImage
from .forms import (
    PhotoForm,
    DiscussionForm,
    MessageForm,
    StudentSelectionForm,
    AdminUserCreationForm,
    AdminClassForm,
    AdminStudentForm,
)


@login_required
def dashboard(request):
    """Tableau de bord principal"""
    user_profile = getattr(request.user, 'profile', None)

    # Les admins n'ont pas besoin de profil initialisé
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    context = {}

    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')
    is_parent = user_profile and user_profile.role == 'parent'
    
    if request.user.is_superuser:
        # Vue admin : statistiques globales
        teachers_count = User.objects.filter(profile__role='teacher').count()
        parents_count = User.objects.filter(profile__role='parent').count()

        context.update({
            'stats': {
                'teachers_count': teachers_count,
                'parents_count': parents_count,
                'classes_count': Class.objects.count(),
                'students_count': Student.objects.count(),
                'photos_count': Photo.objects.count(),
                'discussions_count': Discussion.objects.count(),
                'channels_count': Channel.objects.count(),
                'messages_count': Message.objects.count(),
            },
            'recent_photos_global': Photo.objects.select_related('uploaded_by').order_by('-created_at')[:5],
            'recent_discussions_global': Discussion.objects.select_related('created_by', 'student').order_by('-updated_at')[:5],
        })
    elif is_teacher:
        # Vue pour les enseignants
        classes = Class.objects.filter(teacher=request.user)
        recent_photos = Photo.objects.filter(uploaded_by=request.user)[:5]
        recent_discussions = Discussion.objects.filter(created_by=request.user)[:5]
        
        # --- MODIFICATION ICI ---
        # On cherche : (Est le prof principal) OU (Est dans la liste des invités)
        channels = Channel.objects.filter(
            Q(class_channel__teacher=request.user) | 
            Q(extra_participants=request.user)
        ).distinct() 
        # .distinct() est important pour éviter les doublons si jamais la logique se croise
        
        context.update({
            'classes': classes,
            'recent_photos': recent_photos,
            'recent_discussions': recent_discussions,
            'channels': channels,
        })
    elif is_parent:
        # Vue pour les parents
        children = Student.objects.filter(parents=request.user)
        children_ids = children.values_list('id', flat=True)
        
        # Photos des enfants
        photos = Photo.objects.filter(
            Q(students__in=children_ids) | Q(class_photo__students__in=children_ids)
        ).distinct()[:10]
        
        # Discussions concernant les enfants
        discussions = Discussion.objects.filter(
            Q(student__in=children) | Q(participants=request.user)
        ).distinct()[:10]
        
        # Canaux des classes des enfants
        classes = Class.objects.filter(students__in=children).distinct()
        channels = Channel.objects.filter(class_channel__in=classes)
        
        context.update({
            'children': children,
            'photos': photos,
            'discussions': discussions,
            'channels': channels,
        })
    
    return render(request, 'school/dashboard.html', context)


@login_required
def photo_list(request):
    """Liste des photos"""
    user_profile = getattr(request.user, 'profile', None)
    
    # Les admins n'ont pas besoin de profil initialisé
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')
    is_parent = user_profile and user_profile.role == 'parent'

    if is_teacher:
        photos = Photo.objects.filter(uploaded_by=request.user)
    elif is_parent:
        children = Student.objects.filter(parents=request.user)
        children_ids = children.values_list('id', flat=True)
        photos = Photo.objects.filter(
            Q(students__in=children_ids) | Q(class_photo__students__in=children_ids)
        ).distinct()
    else:
        photos = Photo.objects.none()
    
    # Pagination
    paginator = Paginator(photos, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'school/photo_list.html', {'page_obj': page_obj})


@login_required
def photo_detail(request, pk):
    """Détail d'une photo"""
    photo = get_object_or_404(Photo, pk=pk)
    
    # Vérifier les permissions
    user_profile = getattr(request.user, 'profile', None)
    # Les admins n'ont pas besoin de profil initialisé
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    if user_profile and user_profile.role == 'parent':
        children = Student.objects.filter(parents=request.user)
        children_ids = children.values_list('id', flat=True)
        if not (photo.students.filter(id__in=children_ids).exists() or 
                (photo.class_photo and photo.class_photo.students.filter(id__in=children_ids).exists())):
            messages.error(request, "Vous n'avez pas accès à cette photo.")
            return redirect('school:photo_list')
    
    return render(request, 'school/photo_detail.html', {'photo': photo})


@login_required
def photo_upload(request):
    """Upload de photo (enseignants uniquement)"""
    user_profile = getattr(request.user, 'profile', None)
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')

    if not is_teacher:
        messages.error(request, "Seuls les enseignants peuvent uploader des photos.")
        return redirect('school:dashboard')
    
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.uploaded_by = request.user
            photo.save()
            form.save_m2m()
            messages.success(request, 'Photo uploadée avec succès!')
            return redirect('school:photo_detail', pk=photo.pk)
    else:
        form = PhotoForm(user=request.user)
    
    return render(request, 'school/photo_upload.html', {'form': form})


@login_required
def discussion_list(request):
    """Liste des discussions"""
    user_profile = getattr(request.user, 'profile', None)
    
    # Les admins n'ont pas besoin de profil initialisé
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')
    is_parent = user_profile and user_profile.role == 'parent'

    if is_teacher:
        discussions = Discussion.objects.filter(created_by=request.user)
    elif is_parent:
        children = Student.objects.filter(parents=request.user)
        discussions = Discussion.objects.filter(
            Q(student__in=children) | Q(participants=request.user)
        ).distinct()
    else:
        discussions = Discussion.objects.none()
    
    discussions = discussions.order_by('-updated_at')
    
    return render(request, 'school/discussion_list.html', {'discussions': discussions})


@login_required
def discussion_detail(request, pk):
    """Détail d'une discussion avec messages"""
    discussion = get_object_or_404(Discussion, pk=pk)
    
    # Vérifier les permissions
    if request.user not in discussion.participants.all() and discussion.created_by != request.user:
        messages.error(request, "Vous n'avez pas accès à cette discussion.")
        return redirect('school:discussion_list')
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.author = request.user
            message.discussion = discussion
            message.save()
            messages.success(request, 'Message envoyé!')
            return redirect('school:discussion_detail', pk=pk)
    else:
        form = MessageForm()
    
    messages_list = discussion.messages.all().order_by('created_at')
    
    return render(request, 'school/discussion_detail.html', {
        'discussion': discussion,
        'messages_list': messages_list,
        'form': form,
    })


@login_required
def discussion_create(request):
    """Créer une nouvelle discussion (enseignants uniquement)"""
    user_profile = getattr(request.user, 'profile', None)
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')

    if not is_teacher:
        messages.error(request, "Seuls les enseignants peuvent créer des discussions.")
        return redirect('school:dashboard')
    
    if request.method == 'POST':
        form = DiscussionForm(request.POST, user=request.user)
        if form.is_valid():
            discussion = form.save(commit=False)
            discussion.created_by = request.user
            discussion.save()
            form.save_m2m()
            
            # Ajouter automatiquement les parents si un élève est sélectionné
            if discussion.student:
                discussion.add_parents_automatically()
            
            messages.success(request, 'Discussion créée avec succès!')
            return redirect('school:discussion_detail', pk=discussion.pk)
    else:
        form = DiscussionForm(user=request.user)
    
    return render(request, 'school/discussion_create.html', {'form': form})


@login_required
def channel_list(request):
    """Liste des canaux"""
    user_profile = getattr(request.user, 'profile', None)
    user = request.user
   
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')
    is_parent = user_profile and user_profile.role == 'parent'

    channels = Channel.objects.filter(
        Q(class_channel__teacher=user) |                 # Est le prof principal
        Q(extra_participants=user) |                     # Est invité
        Q(class_channel__students__parents=user)         # Est parent d'un élève
    ).distinct() # distinct() est important pour éviter les doublons
    
    return render(request, 'school/channel_list.html', {'channels': channels})


# @login_required
# def channel_detail(request, pk):
#     """Détail d'un canal avec messages"""
#     channel = get_object_or_404(Channel, pk=pk)
#     user = request.user

#     main_teacher_id = channel.class_channel.teacher_id
#     already_added_ids = channel.extra_participants.values_list('id', flat=True)

#     teachers_available = User.objects.filter(profile__role='teacher') \
#         .exclude(id=main_teacher_id) \
#         .exclude(id__in=already_added_ids)

#     is_main_teacher = (channel.class_channel.teacher == user)

#     # Vérification B : Est-ce un prof invité ?
#     is_guest_teacher = channel.extra_participants.filter(id=user.id).exists()

#     # Vérification C : Est-ce un parent d'un élève de cette classe ?
#     # On cherche s'il existe un élève qui a ce parent ET qui est dans la classe du canal
#     is_parent = Student.objects.filter(
#         parents=user, 
#         class_student=channel.class_channel
#     ).exists()

#     # Vérifier les permissions
#     user_profile = getattr(request.user, 'profile', None)
#     # Les admins n'ont pas besoin de profil initialisé
#     if not user_profile and not request.user.is_superuser:
#         messages.warning(request, 'Votre profil doit être configuré.')
#         return redirect('school:profile_setup')
    
#     # if user_profile and user_profile.role == 'parent':
#     #     children = Student.objects.filter(parents=request.user)
#     if not (is_main_teacher or is_guest_teacher or is_parent or user.is_superuser):
#         # if not channel.class_channel.students.filter(id__in=children.values_list('id', flat=True)).exists():
#         messages.error(request, "Vous n'avez pas accès à ce canal.")
#         return redirect('school:channel_list')
    
#     if request.method == 'POST':
#         form = MessageForm(request.POST)
#         if form.is_valid():
#             message = form.save(commit=False)
#             message.author = request.user
#             message.channel = channel
#             message.save()
#             messages.success(request, 'Message envoyé!')
#             return redirect('school:channel_detail', pk=pk)
#         else:
#             print("ERREUR FORMULAIRE :", form.errors)
#     else:
#         form = MessageForm()

    
#     messages_list = channel.messages.all().order_by('created_at')
    
#     return render(request, 'school/channel_detail.html', {
#         'channel': channel,
#         'teachers_available': teachers_available,
#         'messages_list': messages_list,
#         'form': form,
#     })

@login_required
def channel_detail(request, pk):
    """Détail d'un canal avec messages et upload multiple d'images"""
    channel = get_object_or_404(Channel, pk=pk)
    user = request.user

    # --- Bloc de vérification des permissions (inchangé) ---
    main_teacher_id = channel.class_channel.teacher_id
    already_added_ids = channel.extra_participants.values_list('id', flat=True)

    teachers_available = User.objects.filter(profile__role='teacher') \
        .exclude(id=main_teacher_id) \
        .exclude(id__in=already_added_ids)

    is_main_teacher = (channel.class_channel.teacher == user)
    is_guest_teacher = channel.extra_participants.filter(id=user.id).exists()

    is_parent = Student.objects.filter(
        parents=user, 
        class_student=channel.class_channel
    ).exists()

    user_profile = getattr(request.user, 'profile', None)
    
    if not user_profile and not request.user.is_superuser:
        messages.warning(request, 'Votre profil doit être configuré.')
        return redirect('school:profile_setup')
    
    if not (is_main_teacher or is_guest_teacher or is_parent or user.is_superuser):
        messages.error(request, "Vous n'avez pas accès à ce canal.")
        return redirect('school:channel_list')
    # -------------------------------------------------------

    # --- Début de la modification pour le POST ---
    if request.method == 'POST':
        form = MessageForm(request.POST)
        # On récupère les fichiers bruts qui ont le name="images" dans le HTML
        images = request.FILES.getlist('images') 

        if form.is_valid():
            # 1. On crée l'instance du Message (texte + méta)
            message = form.save(commit=False)
            message.author = request.user
            message.channel = channel # On associe le canal ici pour éviter l'erreur de validation
            message.save() # Le message est maintenant en BDD et a un ID

            # 2. On boucle sur les images récupérées pour créer les objets MessageImage
            for image in images:
                MessageImage.objects.create(message=message, image=image)

            messages.success(request, 'Message envoyé!')
            return redirect('school:channel_detail', pk=pk)
        else:
            print("ERREUR FORMULAIRE :", form.errors)
    else:
        form = MessageForm()
    # --- Fin de la modification ---

    messages_list = channel.messages.all().order_by('created_at')
    
    return render(request, 'school/channel_detail.html', {
        'channel': channel,
        'teachers_available': teachers_available,
        'messages_list': messages_list,
        'form': form,
    })

def add_channel_member(request, channel_id):
    # On s'assure que c'est bien une requête POST (envoi de formulaire)
    if request.method == 'POST':
        channel = get_object_or_404(Channel, id=channel_id)
        
        # On récupère l'ID sélectionné dans le <select name="user_id">
        user_id = request.POST.get('user_id')
        
        if user_id:
            user_to_add = get_object_or_404(User, id=user_id)
            
            # On ajoute l'utilisateur au champ ManyToMany
            channel.extra_participants.add(user_to_add)
            
            messages.success(request, f"{user_to_add.get_full_name()} a été ajouté au channel !")
        
    # On redirige l'utilisateur vers la page du channel
    # (Remplacez 'channel_detail' par le nom exact de votre vue qui affiche le channel)
    return redirect('school:channel_detail', pk=channel_id)

def remove_channel_member(request, channel_id, user_id):
        channel = get_object_or_404(Channel, id=channel_id)
        user_to_remove = get_object_or_404(User, id=user_id)
        
        channel.extra_participants.remove(user_to_remove)
            
        messages.warning(request, f"{user_to_remove.get_full_name()} a été retirer du channel !")

        return redirect('school:channel_detail', pk=channel_id)
    
@login_required
def channel_create(request):
    """Créer un canal pour une classe (enseignants uniquement)"""
    user_profile = getattr(request.user, 'profile', None)
    is_teacher = request.user.is_superuser or (user_profile and user_profile.role == 'teacher')

    if not is_teacher:
        messages.error(request, "Seuls les enseignants peuvent créer des canaux.")
        return redirect('school:dashboard')
    
    classes = Class.objects.filter(teacher=request.user)
    
    if request.method == 'POST':
        class_id = request.POST.get('class_id')
        class_obj = get_object_or_404(Class, pk=class_id, teacher=request.user)
        
        # Vérifier si un canal existe déjà
        if hasattr(class_obj, 'channel'):
            messages.warning(request, 'Un canal existe déjà pour cette classe.')
            return redirect('school:channel_detail', pk=class_obj.channel.pk)
        
        channel = Channel.objects.create(
            name=f"Canal - {class_obj.name}",
            class_channel=class_obj,
            created_by=request.user
        )
        messages.success(request, 'Canal créé avec succès!')
        return redirect('school:channel_detail', pk=channel.pk)
    
    return render(request, 'school/channel_create.html', {'classes': classes})


@login_required
@require_POST
def get_students_for_class(request):
    """API pour récupérer les élèves d'une classe (AJAX)"""
    class_id = request.POST.get('class_id')
    try:
        class_obj = Class.objects.get(pk=class_id)
        students = class_obj.students.all()
        data = [{'id': s.id, 'name': s.full_name} for s in students]
        return JsonResponse({'students': data})
    except Class.DoesNotExist:
        return JsonResponse({'error': 'Classe non trouvée'}, status=404)


@login_required
def profile_setup(request):
    """
    Configuration / affichage du profil utilisateur.

    Les utilisateurs ne peuvent plus créer ou modifier eux-mêmes leur type
    (parent / enseignant). Seul l'administrateur crée les comptes et assigne
    le rôle depuis l'interface d'administration.
    """
    profile = getattr(request.user, 'profile', None)

    # Si l'utilisateur n'a pas de profil, il doit contacter l'admin
    if not profile:
        messages.warning(
            request,
            "Votre profil n'est pas encore configuré. "
            "Veuillez contacter l'administrateur pour qu'il crée votre compte parent/enseignant."
        )
        return render(request, 'school/profile_setup.html', {'profile': None})

    # On ignore toute tentative de POST pour empêcher la modification du rôle
    if request.method == 'POST':
        messages.error(
            request,
            "Vous ne pouvez pas modifier votre type de compte. "
            "Seul l'administrateur peut le faire."
        )
        return redirect('school:profile_setup')

    return render(request, 'school/profile_setup.html', {'profile': profile})


@login_required
def admin_panel(request):
    """
    Interface d'administration interne (simplifiée) pour le superutilisateur :
    - Création d'utilisateurs (parents / enseignants)
    - Création de classes
    - Création d'élèves
    """
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')

    user_form = AdminUserCreationForm(prefix='user')
    class_form = AdminClassForm(prefix='class')
    student_form = AdminStudentForm(prefix='student')

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'user':
            user_form = AdminUserCreationForm(request.POST, prefix='user')
            if user_form.is_valid():
                user_form.save()
                messages.success(request, "Utilisateur créé avec succès.")
                return redirect('school:admin_panel')
        elif form_type == 'class':
            class_form = AdminClassForm(request.POST, prefix='class')
            if class_form.is_valid():
                class_form.save()
                messages.success(request, "Classe créée avec succès.")
                return redirect('school:admin_panel')
        elif form_type == 'student':
            student_form = AdminStudentForm(request.POST, prefix='student')
            if student_form.is_valid():
                student_form.save()
                messages.success(request, "Élève créé avec succès.")
                return redirect('school:admin_panel')

    return render(
        request,
        'school/admin_panel.html',
        {
            'user_form': user_form,
            'class_form': class_form,
            'student_form': student_form,
        },
    )


class CustomLoginView(LoginView):
    """Vue de connexion personnalisée"""
    template_name = 'school/login.html'
    redirect_authenticated_user = True
    
    def form_valid(self, form):
        """Redirection après connexion réussie"""
        messages.success(self.request, f'Bienvenue, {form.get_user().get_full_name() or form.get_user().username}!')
        return super().form_valid(form)


@login_required
def logout_view(request):
    """Vue de déconnexion"""
    logout(request)
    messages.info(request, 'Vous avez été déconnecté avec succès.')
    return redirect('school:login')
