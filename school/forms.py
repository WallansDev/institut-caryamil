from django import forms
from django.contrib.auth.models import User
from .models import Discussion, Message, Student, Class, Profile


class DiscussionForm(forms.ModelForm):
    class Meta:
        model = Discussion
        fields = ['title', 'student']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'student': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            # Limiter les élèves aux classes enseignées
            classes = Class.objects.filter(teacher=user)
            self.fields['student'].queryset = Student.objects.filter(class_student__in=classes)
            self.fields['student'].required = False


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Votre message (optionnel)...',
                # 'image': forms.FileInput(attrs={'class': 'form-control'})
            }),
        }


class StudentSelectionForm(forms.Form):
    student = forms.ModelChoiceField(
        queryset=Student.objects.none(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            classes = Class.objects.filter(teacher=user)
            self.fields['student'].queryset = Student.objects.filter(class_student__in=classes)


class AdminUserCreationForm(forms.ModelForm):
    """
    Formulaire d'administration pour créer un utilisateur + son profil (parent / enseignant).
    Utilisé uniquement par l'admin dans l'interface interne.
    """
    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        label='Type de compte',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    password1 = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    password2 = forms.CharField(
        label='Confirmation du mot de passe',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            self.add_error('password2', 'Les mots de passe ne correspondent pas.')
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data['password1']
        user.set_password(password)
        # On rend l'utilisateur actif par défaut
        user.is_active = True
        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                role=self.cleaned_data['role'],
            )
        return user


class AdminClassForm(forms.ModelForm):
    """Formulaire d'administration pour créer une classe."""

    class Meta:
        model = Class
        fields = ['name', 'grade', 'teacher']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'grade': forms.TextInput(attrs={'class': 'form-control'}),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limiter les enseignants aux utilisateurs ayant un profil "teacher"
        self.fields['teacher'].queryset = User.objects.filter(profile__role='teacher')


class AdminStudentForm(forms.ModelForm):
    """Formulaire d'administration pour créer un élève."""

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'date_of_birth', 'class_student', 'parents']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'class_student': forms.Select(attrs={'class': 'form-control'}),
            'parents': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Limiter les parents aux utilisateurs ayant un profil "parent"
        self.fields['parents'].queryset = User.objects.filter(profile__role='parent')


class AdminUserEditForm(forms.ModelForm):
    """
    Formulaire d'administration pour éditer un utilisateur existant.
    Le mot de passe est optionnel (uniquement si on veut le changer).
    """
    role = forms.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        label='Type de compte',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    password1 = forms.CharField(
        label='Nouveau mot de passe (laisser vide pour ne pas changer)',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=False
    )
    password2 = forms.CharField(
        label='Confirmation du mot de passe',
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        required=False
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Pré-remplir le rôle si l'utilisateur a un profil
        if self.instance and hasattr(self.instance, 'profile'):
            self.fields['role'].initial = self.instance.profile.role

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')
        if password1 or password2:
            if password1 != password2:
                self.add_error('password2', 'Les mots de passe ne correspondent pas.')
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password1')
        
        # Changer le mot de passe uniquement s'il a été fourni
        if password:
            user.set_password(password)
        
        if commit:
            user.save()
            # Mettre à jour ou créer le profil
            profile, created = Profile.objects.get_or_create(user=user)
            profile.role = self.cleaned_data['role']
            profile.save()
        return user