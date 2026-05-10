from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Sum
from .models import Venta

def lista_ventas(request):
    ventas = Venta.objects.select_related(
        'cliente', 'sucursal', 'vendedor', 'metodo_pago'
    ).all().order_by('-fecha')

    total_general = ventas.aggregate(total=Sum('total'))['total'] or 0

    paginator = Paginator(ventas, 100)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'ventas/lista_ventas.html', {
        'page_obj': page_obj,
        'total_general': total_general,
    })