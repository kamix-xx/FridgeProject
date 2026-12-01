from django import forms
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import PasswordResetForm, UserCreationForm
from urllib.parse import urlparse

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'first_name')


class SitePasswordResetForm(PasswordResetForm):
    def save(self, **kwargs):
        site_url = urlparse(settings.SITE_URL)
        kwargs['domain_override'] = site_url.netloc
        kwargs['use_https'] = site_url.scheme == 'https'
        return super().save(**kwargs)
