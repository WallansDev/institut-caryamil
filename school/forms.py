from django import forms
from django.contrib.auth.models import User
from .models import Photo, Discussion, Message, Student, Class, Profile


class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title', 'description', 'image', 'students', 'class_photo']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'students': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'class_photo': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            # Limiter les classes aux classes enseignées par l'utilisateur
            self.fields['class_photo'].queryset = Class.objects.filter(teacher=user)
            # Limiter les élèves aux classes enseignées
            classes = Class.objects.filter(teacher=user)
            self.fields['students'].queryset = Student.objects.filter(class_student__in=classes)
            
            # Rendre les champs optionnels
            self.fields['students'].required = False
            self.fields['class_photo'].required = False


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
        label='Type de compte'
    )
    password1 = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput
    )
    password2 = forms.CharField(
        label='Confirmation du mot de passe',
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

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

