from django import forms
from .models import stores   # IMPORTANTE: para cargar las tiendas


from django import forms
from .models import stores

class newstoreform(forms.ModelForm):
    class Meta:
        model = stores
        fields = ['name', 'description']  # los campos que quieras editar
        widgets = {
            'name': forms.TextInput(attrs={'class': 'textinp'}),
            'description': forms.Textarea(attrs={'class': 'textinp'}),
        }


class newproductform(forms.Form):
    title = forms.CharField(
        label='Title', max_length=100,
        widget=forms.TextInput(attrs={'class': 'textinp'}))
    
    price = forms.FloatField(
        label='Price',
        widget=forms.NumberInput(attrs={'class': 'textinp'}))
    
    # CAMBIO IMPORTANTE: ahora es SELECT en lugar de TextInput
    store = forms.ModelChoiceField(
        label='Store',
        queryset=stores.objects.all(),
        widget=forms.Select(attrs={'class': 'textinp'})
    )


class newcontactform(forms.Form):
    email = forms.CharField(
        label='Email', max_length=100,
        widget=forms.TextInput(attrs={'class': 'textinp'}))


class StoreForm(forms.ModelForm):
    class Meta:
        model = stores
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'textinp'}),
            'description': forms.Textarea(attrs={'class': 'textinp'}),
        }




