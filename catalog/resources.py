"""Excel (xlsx) ile toplu ürün ve ürün grubu aktarımı (django-import-export).

Sütun başlıkları Türkçedir; dışa aktarılan dosya içe aktarma için şablon olarak
kullanılabilir. Fotoğraflar Excel'le taşınmaz, panelden ürün ürün yüklenir.
"""

from import_export import fields, resources
from import_export.widgets import BooleanWidget, ForeignKeyWidget, IntegerWidget

from .models import Product, ProductGroup


class TrBooleanWidget(BooleanWidget):
    """Evet/Hayır, E/H, 1/0, Doğru/Yanlış, True/False kabul eder; boş = Evet."""

    TRUE = {"evet", "e", "1", "doğru", "dogru", "true", "x", "var"}
    FALSE = {"hayır", "hayir", "h", "0", "yanlış", "yanlis", "false", "yok"}

    def clean(self, value, row=None, **kwargs):
        text = str(value).strip().lower() if value is not None else ""
        if text in self.FALSE:
            return False
        if text == "" or text in self.TRUE:
            return True
        raise ValueError(f"“{value}” anlaşılamadı; Evet ya da Hayır yazın.")

    def render(self, value, obj=None, **kwargs):
        return "Evet" if value else "Hayır"


class GroupByNameWidget(ForeignKeyWidget):
    def clean(self, value, row=None, **kwargs):
        name = str(value or "").strip()
        if not name:
            raise ValueError("Ürün grubu boş olamaz.")
        group = ProductGroup.objects.filter(name__iexact=name).first()
        if group is None:
            names = ", ".join(ProductGroup.objects.values_list("name", flat=True))
            raise ValueError(f"“{name}” adında ürün grubu yok. Mevcut gruplar: {names}")
        return group


class ProductResource(resources.ModelResource):
    group = fields.Field(attribute="group", column_name="Ürün grubu", widget=GroupByNameWidget(ProductGroup, "name"))
    name = fields.Field(attribute="name", column_name="Ürün adı")
    code = fields.Field(attribute="code", column_name="Ürün kodu")
    short_description = fields.Field(attribute="short_description", column_name="Kısa açıklama")
    description = fields.Field(attribute="description", column_name="Ayrıntılı açıklama")
    badge = fields.Field(attribute="badge", column_name="Rozet")
    is_active = fields.Field(attribute="is_active", column_name="Yayında", widget=TrBooleanWidget())
    is_featured = fields.Field(attribute="is_featured", column_name="Öne çıkan", widget=TrBooleanWidget())
    order = fields.Field(attribute="order", column_name="Sıra", widget=IntegerWidget())

    class Meta:
        model = Product
        fields = ("group", "name", "code", "short_description", "description", "badge", "is_active", "is_featured", "order")
        export_order = fields
        import_id_fields = ()
        skip_unchanged = True
        report_skipped = True
        clean_model_instances = True

    def before_import_row(self, row, **kwargs):
        # Boş hücreler: metinler "", sayılar 0, evet/hayır sütunları boşsa Evet/Hayır varsayılanı
        for column in ("Ürün kodu", "Kısa açıklama", "Ayrıntılı açıklama", "Rozet"):
            if row.get(column) is None:
                row[column] = ""
        if row.get("Öne çıkan") in (None, ""):
            row["Öne çıkan"] = "Hayır"
        if row.get("Sıra") in (None, ""):
            row["Sıra"] = 0

    def get_instance(self, instance_loader, row):
        """Önce ürün koduna, kod yoksa grup + ada göre mevcut ürünü bulur (güncelleme)."""
        code = str(row.get("Ürün kodu") or "").strip()
        if code:
            return Product.objects.filter(code__iexact=code).first()
        name = str(row.get("Ürün adı") or "").strip()
        group = str(row.get("Ürün grubu") or "").strip()
        if name and group:
            return Product.objects.filter(name__iexact=name, group__name__iexact=group).first()
        return None


class ProductGroupResource(resources.ModelResource):
    name = fields.Field(attribute="name", column_name="Grup adı")
    short_description = fields.Field(attribute="short_description", column_name="Kısa açıklama")
    description = fields.Field(attribute="description", column_name="Açıklama")
    badge = fields.Field(attribute="badge", column_name="Rozet")
    is_active = fields.Field(attribute="is_active", column_name="Yayında", widget=TrBooleanWidget())
    show_on_home = fields.Field(attribute="show_on_home", column_name="Anasayfada", widget=TrBooleanWidget())
    order = fields.Field(attribute="order", column_name="Sıra", widget=IntegerWidget())

    class Meta:
        model = ProductGroup
        fields = ("name", "short_description", "description", "badge", "is_active", "show_on_home", "order")
        export_order = fields
        import_id_fields = ()
        skip_unchanged = True
        report_skipped = True

    def before_import_row(self, row, **kwargs):
        for column in ("Kısa açıklama", "Açıklama", "Rozet"):
            if row.get(column) is None:
                row[column] = ""
        if row.get("Sıra") in (None, ""):
            row["Sıra"] = 0

    def get_instance(self, instance_loader, row):
        name = str(row.get("Grup adı") or "").strip()
        return ProductGroup.objects.filter(name__iexact=name).first() if name else None
