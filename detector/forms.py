from django import forms

class MEssageForm(forms.Form):
    text = forms.CharField(widget=forms.Textarea(attrs={'class':'form-control','placeholder':'Enter your message here...'}))