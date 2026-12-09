from django import forms
from django.db.models import Q
from .models import Promocion, Producto

# Formulario basado en el modelo Promocion.
class PromocionForm(forms.ModelForm):
    # Configuración del formulario.
    class Meta:
        # Modelo que se guardará.
        model = Promocion
        # Campos que aparecerán en pantalla.
        fields = ["nombre", "descripcion", "descuento", "fecha_inicio", "fecha_fin", "tipo"]
        # Personaliza cómo se muestran las fechas.
        widgets = {
            # Control HTML de fecha para inicio.
            "fecha_inicio": forms.DateInput(attrs={"type": "date"}),
            # Control HTML de fecha para fin.
            "fecha_fin": forms.DateInput(attrs={"type": "date"}),
        }
    # Valida conjuntamente las dos fechas.
    def clean(self):
        # Ejecuta primero las validaciones normales de cada campo.
        datos = super().clean()
        # Obtiene la fecha inicial validada.
        inicio = datos.get("fecha_inicio")
        # Obtiene la fecha final validada.
        fin = datos.get("fecha_fin")
        # Comprueba que ambas fechas se hayan introducido.
        if inicio and fin and inicio >= fin:
            # Añade el error al campo de fecha final.
            self.add_error("fecha_fin", "La fecha fin debe ser posterior a la fecha de inicio.")
        # Obtiene la descripción de la promoción.
        descripcion = datos.get("descripcion")
        # La descripción debe tener al menos 100 caracteres.
        if descripcion and len(descripcion) < 100:
            self.add_error("descripcion", "La descripción debe tener al menos 100 caracteres.")
        # Obtiene el porcentaje de descuento.
        descuento = datos.get("descuento")
        # El descuento debe estar entre 0 y 100.
        if descuento is not None and not 0 <= descuento <= 100:
            self.add_error("descuento", "El descuento debe estar entre 0 y 100.")
        # Devuelve los datos para continuar el proceso de validación.
        return datos

# Formulario basado en el modelo Producto.
class ProductoForm(forms.ModelForm):
    # Configuración del formulario.
    class Meta:
        # Modelo que se guardará.
        model = Producto
        # Campos que el usuario puede modificar.
        fields = ["nombre", "descripcion", "precio", "usuarios", "promocion"]
    def clean(self):
        # Ejecuta primero las validaciones normales de ModelForm.
        datos = super().clean()
        # Obtiene la descripción.
        descripcion = datos.get("descripcion")
        # La descripción no puede superar 150 caracteres (max_length ya lo controla)
        # y en este ejemplo debe tener al menos 100.
        if descripcion and len(descripcion) < 100:
            self.add_error("descripcion", "La descripción debe tener al menos 100 caracteres.")
        # Obtiene el precio.
        precio = datos.get("precio")
        # El precio no puede ser negativo.
        if precio is not None and precio < 0:
            self.add_error("precio", "El precio no puede ser negativo.")
        # Devuelve los datos validados.
        return datos

# Formulario independiente para buscar productos.
class BusquedaProductoForm(forms.Form):
    # Texto opcional para buscar por nombre o descripción.
    texto = forms.CharField(required=False, label="Nombre o texto")
    # Fecha inicial opcional para buscar promociones.
    fecha_inicio = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Fecha final opcional para buscar promociones.
    fecha_fin = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    # Descuento mínimo opcional.
    descuento_min = forms.DecimalField(required=False, min_value=0, max_value=100)
    # Descuento máximo opcional.
    descuento_max = forms.DecimalField(required=False, min_value=0, max_value=100)
    # Comprueba que los rangos introducidos sean coherentes.
    def clean(self):
        # Ejecuta validaciones individuales.
        datos = super().clean()
        # Obtiene descuento mínimo.
        minimo = datos.get("descuento_min")
        # Obtiene descuento máximo.
        maximo = datos.get("descuento_max")
        # Rechaza un mínimo superior al máximo.
        if minimo is not None and maximo is not None and minimo > maximo:
            # Añade el error al campo máximo.
            self.add_error("descuento_max", "El descuento máximo debe ser igual o superior al mínimo.")
        # Obtiene fecha de inicio.
        inicio = datos.get("fecha_inicio")
        # Obtiene fecha de fin.
        fin = datos.get("fecha_fin")
        # Rechaza una fecha inicial posterior a la final.
        if inicio and fin and inicio > fin:
            # Añade el error al campo final.
            self.add_error("fecha_fin", "La fecha final no puede ser anterior a la inicial.")
        # Devuelve los datos validados.
        return datos

# Recibe un formulario validado y devuelve productos filtrados.
def filtrar_productos(formulario, productos):
    # Si el formulario no es válido, no aplica los filtros.
    if not formulario.is_valid():
        # Devuelve el queryset original.
        return productos
    # Obtiene los valores ya validados.
    datos = formulario.cleaned_data
    # Lee el texto y elimina espacios sobrantes.
    texto = datos.get("texto", "").strip()
    # Si hay texto, busca en nombre o descripción.
    if texto:
        # Q permite que coincida el nombre O la descripción.
        productos = productos.filter(Q(nombre__icontains=texto) | Q(descripcion__icontains=texto))
    # Obtiene fecha inicial.
    inicio = datos.get("fecha_inicio")
    # Filtra promociones cuya fecha inicial sea igual o posterior.
    if inicio:
        # El doble guion bajo permite filtrar por un campo de la relación.
        productos = productos.filter(promocion__fecha_inicio__gte=inicio)
    # Obtiene fecha final.
    fin = datos.get("fecha_fin")
    # Filtra promociones cuya fecha final sea igual o anterior.
    if fin:
        productos = productos.filter(promocion__fecha_fin__lte=fin)
    # Obtiene descuento mínimo.
    minimo = datos.get("descuento_min")
    # Si existe, busca descuentos desde ese valor.
    if minimo is not None:
        # gte significa greater than or equal.
        productos = productos.filter(promocion__descuento__gte=minimo)
    # Obtiene descuento máximo.
    maximo = datos.get("descuento_max")
    # Si existe, busca descuentos hasta ese valor.
    if maximo is not None:
        # lte significa less than or equal.
        productos = productos.filter(promocion__descuento__lte=maximo)
    # distinct evita productos duplicados si se combinan relaciones múltiples.
    return productos.distinct()
