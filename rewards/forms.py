from django import forms

from dealers.forms import PHONE_RE

from .models import normalize_code


class CouponForm(forms.Form):
    full_name = forms.CharField(
        label="Ad soyad", max_length=120, widget=forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Adınız ve soyadınız"})
    )
    phone = forms.CharField(
        label="Telefon",
        max_length=20,
        widget=forms.TextInput(attrs={"type": "tel", "autocomplete": "tel", "inputmode": "tel", "placeholder": "05xx xxx xx xx"}),
        help_text="Yıldızlarınız bu numaraya bağlı kartta toplanır.",
    )
    code = forms.CharField(
        label="Kupon kodu",
        max_length=12,
        widget=forms.TextInput(
            attrs={"autocomplete": "off", "autocapitalize": "characters", "spellcheck": "false", "placeholder": "ABCD-2345"}
        ),
    )
    kvkk_consent = forms.BooleanField(label="Kişisel verilerimin yıldız programı için işlenmesini kabul ediyorum.")
    # Spam tuzağı
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}))

    def __init__(self, *args, card=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["kvkk_consent"].error_messages["required"] = "Devam etmek için onay vermeniz gerekiyor."
        if card:
            # Kart zaten açık: yalnızca kod yeterli.
            for name in ("full_name", "phone", "kvkk_consent"):
                self.fields[name].required = False
                self.fields[name].widget = forms.HiddenInput()

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not self.fields["phone"].required and not phone:
            return phone
        if not PHONE_RE.match(phone) or sum(c.isdigit() for c in phone) < 7:
            raise forms.ValidationError("Lütfen geçerli bir telefon numarası girin.")
        return phone

    def clean_code(self):
        code = normalize_code(self.cleaned_data["code"])
        if len(code) != 9:
            raise forms.ValidationError("Kupon kodu 8 karakterdir, ör. ABCD-2345.")
        return code

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Geçersiz gönderim.")
        return ""
