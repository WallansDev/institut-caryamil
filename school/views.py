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
from .models import Profile, Class, Student, Discussion, Channel, Message, MessageImage
from .forms import (
    DiscussionForm,
    MessageForm,
    StudentSelectionForm,
    AdminUserCreationForm,
    AdminClassForm,
    AdminStudentForm,
    AdminUserEditForm,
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
                'photos_count': MessageImage.objects.count(),
                'discussions_count': Discussion.objects.count(),
                'channels_count': Channel.objects.count(),
                'messages_count': Message.objects.count(),
            },
            'recent_photos_global': MessageImage.objects.select_related('message__author').order_by('-message__created_at')[:5],
            'recent_discussions_global': Discussion.objects.select_related('created_by', 'student').order_by('-updated_at')[:5],
        })
    elif is_teacher:
        # Vue pour les enseignants
        classes = Class.objects.filter(teacher=request.user)
        
        # Récupérer les discussions accessibles
        my_discussions = Discussion.objects.filter(
            Q(participants=request.user) | Q(created_by=request.user)
        ).distinct()
        
        # Récupérer les canaux accessibles
        channels = Channel.objects.filter(
            Q(class_channel__teacher=request.user) | 
            Q(extra_participants=request.user)
        ).distinct()
        
        # Photos récentes de toutes les discussions et canaux accessibles
        recent_photos = MessageImage.objects.filter(
            Q(message__discussion__in=my_discussions) |
            Q(message__channel__in=channels)
        ).select_related('message', 'message__author').order_by('-message__created_at')[:5]
        
        recent_discussions = Discussion.objects.filter(
            Q(created_by=request.user) | Q(participants=request.user)
        ).distinct().order_by('-updated_at')[:5]
        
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
        
        # Photos des enfants via les canaux de leurs classes
        classes = Class.objects.filter(students__in=children).distinct()
        channels_ids = Channel.objects.filter(class_channel__in=classes).values_list('id', flat=True)
        discussions_ids = Discussion.objects.filter(
            Q(student__in=children) | Q(participants=request.user) | Q(created_by=request.user)
        ).values_list('id', flat=True)
        
        photos = MessageImage.objects.filter(
            Q(message__channel__id__in=channels_ids) | 
            Q(message__discussion__id__in=discussions_ids)
        ).select_related('message').distinct()[:10]
        
        # Discussions concernant les enfants
        discussions = Discussion.objects.filter(
            Q(student__in=children) | Q(participants=request.user) | Q(created_by=request.user)
        ).distinct()[:10]
        
        # Canaux des classes des enfants
        channels = Channel.objects.filter(class_channel__in=classes)
        
        context.update({
            'children': children,
            'photos': photos,
            'discussions': discussions,
            'channels': channels,
        })
    
    return render(request, 'school/dashboard.html', context)



@login_required
def user_media_gallery(request):
    user = request.user

    # 1. Récupérer les discussions accessibles (où l'utilisateur est participant OU créateur)
    my_discussions = Discussion.objects.filter(
        Q(participants=user) | Q(created_by=user)
    ).distinct()

    # 2. Récupérer les canaux accessibles
    if user.is_superuser:
        my_channels = Channel.objects.all()
    else:
        my_channels = Channel.objects.filter(
            Q(class_channel__teacher=user) |          # Est le prof principal
            Q(extra_participants=user) |              # Est un prof invité
            Q(class_channel__students__parents=user)  # Est un parent d'élève de la classe
        ).distinct()

    # 3. Récupérer toutes les images (discussions + canaux)
    images_list = MessageImage.objects.filter(
        Q(message__discussion__in=my_discussions) |
        Q(message__channel__in=my_channels)
    ).select_related(
        'message', 
        'message__author', 
        'message__discussion', 
        'message__channel'
    ).order_by('-message__created_at')

    # 4. Pagination
    paginator = Paginator(images_list, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'school/photo_list.html', {
        'page_obj': page_obj,
    })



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
            Q(student__in=children) | Q(participants=request.user) | Q(created_by=request.user)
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
        images = request.FILES.getlist('images')

        if form.is_valid():
            message = form.save(commit=False)
            message.author = request.user
            message.discussion = discussion
            message.save()
            for image in images:
                MessageImage.objects.create(message=message, image=image)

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


@login_required
def channel_detail(request, pk):
    """Détail d'un canal avec messages et upload multiple d'images"""
    channel = get_object_or_404(Channel, pk=pk)
    user = request.user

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

    if request.method == 'POST':
        form = MessageForm(request.POST)
        images = request.FILES.getlist('images') 

        if form.is_valid():
            message = form.save(commit=False)
            message.author = request.user
            message.channel = channel
            message.save()

            for image in images:
                MessageImage.objects.create(message=message, image=image)

            messages.success(request, 'Message envoyé!')
            return redirect('school:channel_detail', pk=pk)
        else:
            print("ERREUR FORMULAIRE :", form.errors)
    else:
        form = MessageForm()

    messages_list = channel.messages.all().order_by('created_at')
    
    return render(request, 'school/channel_detail.html', {
        'channel': channel,
        'teachers_available': teachers_available,
        'messages_list': messages_list,
        'form': form,
    })

def add_channel_member(request, channel_id):
    if request.method == 'POST':
        channel = get_object_or_404(Channel, id=channel_id)
        
        user_id = request.POST.get('user_id')
        
        if user_id:
            user_to_add = get_object_or_404(User, id=user_id)
            
            channel.extra_participants.add(user_to_add)
            
            messages.success(request, f"{user_to_add.get_full_name()} a été ajouté au channel !")
        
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

    if not profile:
        messages.warning(
            request,
            "Votre profil n'est pas encore configuré. "
            "Veuillez contacter l'administrateur pour qu'il crée votre compte parent/enseignant."
        )
        return render(request, 'school/profile_setup.html', {'profile': None})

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
    - Affichage et gestion de toutes les données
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

    # Récupérer toutes les données pour affichage
    users = User.objects.filter(profile__isnull=False).select_related('profile').order_by('-date_joined')
    classes = Class.objects.all().select_related('teacher').order_by('name')
    students = Student.objects.all().select_related('class_student').prefetch_related('parents').order_by('last_name', 'first_name')

    return render(
        request,
        'school/admin_panel.html',
        {
            'user_form': user_form,
            'class_form': class_form,
            'student_form': student_form,
            'users': users,
            'classes': classes,
            'students': students,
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


# ======= Vues d'administration : Édition et Suppression =======

@login_required
def admin_user_edit(request, user_id):
    """Éditer un utilisateur existant"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        form = AdminUserEditForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f"L'utilisateur {user.username} a été modifié avec succès.")
            return redirect('school:admin_panel')
    else:
        form = AdminUserEditForm(instance=user)
    
    return render(request, 'school/admin_edit_user.html', {
        'form': form,
        'user_obj': user,
    })


@login_required
def admin_user_delete(request, user_id):
    """Supprimer un utilisateur"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        username = user.username
        user.delete()
        messages.success(request, f"L'utilisateur {username} a été supprimé avec succès.")
        return redirect('school:admin_panel')
    
    return render(request, 'school/admin_delete_user.html', {
        'user_obj': user,
    })


@login_required
def admin_class_edit(request, class_id):
    """Éditer une classe existante"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    class_obj = get_object_or_404(Class, pk=class_id)
    
    if request.method == 'POST':
        form = AdminClassForm(request.POST, instance=class_obj)
        if form.is_valid():
            form.save()
            messages.success(request, f"La classe {class_obj.name} a été modifiée avec succès.")
            return redirect('school:admin_panel')
    else:
        form = AdminClassForm(instance=class_obj)
    
    return render(request, 'school/admin_edit_class.html', {
        'form': form,
        'class_obj': class_obj,
    })


@login_required
def admin_class_delete(request, class_id):
    """Supprimer une classe"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    class_obj = get_object_or_404(Class, pk=class_id)
    
    if request.method == 'POST':
        class_name = class_obj.name
        class_obj.delete()
        messages.success(request, f"La classe {class_name} a été supprimée avec succès.")
        return redirect('school:admin_panel')
    
    return render(request, 'school/admin_delete_class.html', {
        'class_obj': class_obj,
    })


@login_required
def admin_student_edit(request, student_id):
    """Éditer un élève existant"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    student = get_object_or_404(Student, pk=student_id)
    
    if request.method == 'POST':
        form = AdminStudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"L'élève {student.full_name} a été modifié avec succès.")
            return redirect('school:admin_panel')
    else:
        form = AdminStudentForm(instance=student)
    
    return render(request, 'school/admin_edit_student.html', {
        'form': form,
        'student': student,
    })


@login_required
def admin_student_delete(request, student_id):
    """Supprimer un élève"""
    if not request.user.is_superuser:
        messages.error(request, "Accès réservé à l'administrateur.")
        return redirect('school:dashboard')
    
    student = get_object_or_404(Student, pk=student_id)
    
    if request.method == 'POST':
        student_name = student.full_name
        student.delete()
        messages.success(request, f"L'élève {student_name} a été supprimé avec succès.")
        return redirect('school:admin_panel')
    
    return render(request, 'school/admin_delete_student.html', {
        'student': student,
    })
