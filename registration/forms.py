from django import forms
from .models import User
from django.contrib.auth.hashers import make_password

class UserForm(forms.ModelForm):
    # password input should be masked and not required when editing
    password = forms.CharField(widget=forms.PasswordInput, required=False)

    class Meta:
        model=User
        fields=('name', 'photo', 'email', 'password', 'mobile_number', 'date_of_birth')

    def __init__(self, *args, **kwargs):
        super(UserForm, self).__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs['class'] = 'form-control'
    def save(self, commit=True):
        user = super(UserForm, self).save(commit=False)
        pwd = self.cleaned_data.get('password')
        # hash new password if provided
        if pwd:
            user.password = make_password(pwd)
        elif user.pk:
            # keep existing password when editing
            user.password = User.objects.get(pk=user.pk).password
        if commit:
            user.save()
        return user
