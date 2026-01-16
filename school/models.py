from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """Profil étendu pour les utilisateurs (enseignants et parents)"""
    ROLE_CHOICES = [
        ('teacher', 'Enseignant'),
        ('parent', 'Parent'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Profil'
        verbose_name_plural = 'Profils'
    
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.get_role_display()})"


class Class(models.Model):
    """Classe scolaire"""
    name = models.CharField(max_length=100, verbose_name='Nom de la classe')
    grade = models.CharField(max_length=50, verbose_name='Niveau')
    teacher = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        limit_choices_to={'profile__role': 'teacher'},
        related_name='taught_classes',
        verbose_name='Enseignant'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Classe'
        verbose_name_plural = 'Classes'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} - {self.grade}"


class Student(models.Model):
    """Élève"""
    first_name = models.CharField(max_length=100, verbose_name='Prénom')
    last_name = models.CharField(max_length=100, verbose_name='Nom')
    date_of_birth = models.DateField(verbose_name='Date de naissance', null=True, blank=True)
    class_student = models.ForeignKey(
        Class, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name='students',
        verbose_name='Classe'
    )
    parents = models.ManyToManyField(
        User,
        limit_choices_to={'profile__role': 'parent'},
        related_name='children',
        verbose_name='Parents'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Élève'
        verbose_name_plural = 'Élèves'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Photo(models.Model):
    """Photo d'un élève ou d'une classe"""
    title = models.CharField(max_length=200, verbose_name='Titre')
    description = models.TextField(blank=True, verbose_name='Description')
    image = models.ImageField(
        upload_to='photos/%Y/%m/%d/',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif'])],
        verbose_name='Image'
    )
    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={'profile__role': 'teacher'},
        related_name='uploaded_photos',
        verbose_name='Uploadé par'
    )
    students = models.ManyToManyField(
        Student,
        related_name='photos',
        blank=True,
        verbose_name='Élèves concernés'
    )
    class_photo = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name='photos',
        null=True,
        blank=True,
        verbose_name='Classe'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Photo'
        verbose_name_plural = 'Photos'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title


class Discussion(models.Model):
    """Discussion privée entre enseignants et parents"""
    title = models.CharField(max_length=200, verbose_name='Titre')
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to={'profile__role': 'teacher'},
        related_name='created_discussions',
        verbose_name='Créé par'
    )
    participants = models.ManyToManyField(
        User,
        related_name='discussions',
        verbose_name='Participants'
    )
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='discussions',
        null=True,
        blank=True,
        verbose_name='Élève concerné'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Discussion'
        verbose_name_plural = 'Discussions'
        ordering = ['-updated_at']
    
    def __str__(self):
        return self.title
    
    def add_parents_automatically(self):
        """Ajoute automatiquement les parents de l'élève concerné"""
        if self.student:
            parents = self.student.parents.all()
            self.participants.add(*parents)


class Channel(models.Model):
    """Canal de communication pour une classe"""
    name = models.CharField(max_length=200, verbose_name='Nom du canal')
    description = models.TextField(blank=True, verbose_name='Description')
    class_channel = models.OneToOneField(
        Class,  
        on_delete=models.CASCADE,
        related_name='channel',
        verbose_name='Classe'
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={'profile__role': 'teacher'},
        related_name='created_channels',
        verbose_name='Créé par'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    extra_participants = models.ManyToManyField(
        User, 
        related_name='joined_channels', 
        blank=True, 
        help_text="Participants ajoutés manuellement (autres profs, etc.)"
    )
    
    class Meta:
        verbose_name = 'Canal'
        verbose_name_plural = 'Canaux'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.class_channel.name})"
    
    def get_participants(self):
        """Retourne tous les participants du canal (enseignant + parents des élèves)"""
        participants = []
        if self.class_channel.teacher:
            participants.append(self.class_channel.teacher)
        for student in self.class_channel.students.all():
            participants.extend(student.parents.all())
        return list(set(participants))  # Supprime les doublons


@receiver(post_save, sender=Class)
def create_class_channel(sender, instance, created, **kwargs):
    """
    Crée automatiquement un canal de discussion par défaut lorsqu'une classe est créée.
    Le canal est lié à la classe et, si un enseignant est déjà défini, il est mis comme créateur.
    """
    if not created:
        return

    # Si un canal existe déjà (cas très rare), on ne recrée pas
    if hasattr(instance, 'channel'):
        return

    Channel.objects.create(
        name=f"Canal - {instance.name}",
        class_channel=instance,
        created_by=instance.teacher if instance.teacher else None,
    )


class Message(models.Model):
    """Message dans une discussion ou un canal"""
    content = models.TextField(verbose_name='Contenu')
    image = models.ImageField(upload_to='message_images/', blank=True, null=True)
    
    # author = models.ForeignKey(
    #     User,
    #     on_delete=models.CASCADE,
    #     related_name='messages',
    #     verbose_name='Auteur'
    # )
    # discussion = models.ForeignKey(
    #     Discussion,
    #     on_delete=models.CASCADE,
    #     related_name='messages',
    #     null=True,
    #     blank=True,
    #     verbose_name='Discussion'
    # )
    # channel = models.ForeignKey(
    #     Channel,
    #     on_delete=models.CASCADE,
    #     related_name='messages',
    #     null=True,
    #     blank=True,
    #     verbose_name='Canal'
    # )
    # created_at = models.DateTimeField(auto_now_add=True)

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='messages')
    discussion = models.ForeignKey(Discussion, on_delete=models.CASCADE, related_name='messages', null=True, blank=True)
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='messages', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
        ordering = ['created_at']
    
    def __str__(self):
        return f"Message de {self.author.username} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
    
    # def clean(self):
    #     from django.core.exceptions import ValidationError
    #     if not self.discussion and not self.channel:
    #         raise ValidationError('Un message doit être associé à une discussion ou un canal.')
    #     if self.discussion and self.channel:
    #         raise ValidationError('Un message ne peut pas être associé à la fois à une discussion et un canal.')

class MessageImage(models.Model):
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='message_images/')