import re

from django import forms

from catalog.models import ProductGroup

from .models import BusinessType, DealerApplication, Region

PHONE_RE = re.compile(r"^[\d\s()+\-]{7,20}$")


class DealerApplicationForm(forms.ModelForm):
    # Spam tuzağı: gerçek kullanıcılar görmez, botlar doldurur.
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}))

    class Meta:
        model = DealerApplication
        fields = [
            "full_name",
            "company",
            "phone",
            "email",
            "region",
            "business_type",
            "product_groups",
            "message",
            "kvkk_consent",
        ]
        widgets = {
            "full_name": forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Adınız ve soyadınız"}),
            "company": forms.TextInput(attrs={"autocomplete": "organization", "placeholder": "Firma veya mağaza adı"}),
            "phone": forms.TextInput(
                attrs={"type": "tel", "autocomplete": "tel", "inputmode": "tel", "placeholder": "05xx xxx xx xx"}
            ),
            "email": forms.EmailInput(attrs={"autocomplete": "email", "placeholder": "ornek@firma.com"}),
            "business_type": forms.RadioSelect,
            "product_groups": forms.CheckboxSelectMultiple,
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Eklemek istedikleriniz (isteğe bağlı)"}),
        }

    def __init__(self, *args, consent_label=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["region"].queryset = Region.objects.filter(is_active=True)
        self.fields["region"].empty_label = "Bölge seçin"
        self.fields["business_type"].queryset = BusinessType.objects.filter(is_active=True)
        self.fields["business_type"].empty_label = None
        self.fields["product_groups"].queryset = ProductGroup.objects.filter(is_active=True)
        self.fields["email"].required = False
        self.fields["kvkk_consent"].required = True
        if consent_label:
            self.fields["kvkk_consent"].label = consent_label
        self.fields["kvkk_consent"].error_messages["required"] = "Devam etmek için onay vermeniz gerekiyor."

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_RE.match(phone) or sum(c.isdigit() for c in phone) < 7:
            raise forms.ValidationError("Lütfen geçerli bir telefon numarası girin.")
        return phone

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Geçersiz gönderim.")
        return ""
