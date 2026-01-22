from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages


class CustomLoginView(LoginView):
    """Vue de connexion personnalisée"""
    template_name = 'accounts/login.html'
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
    return redirect('accounts:login')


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
        return render(request, 'accounts/profile_setup.html', {'profile': None})

    if request.method == 'POST':
        messages.error(
            request,
            "Vous ne pouvez pas modifier votre type de compte. "
            "Seul l'administrateur peut le faire."
        )
        return redirect('accounts:profile_setup')

    return render(request, 'accounts/profile_setup.html', {'profile': profile})
