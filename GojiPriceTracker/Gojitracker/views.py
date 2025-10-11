from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Track
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from decimal import Decimal
from django.db import IntegrityError

def dashboard (request):
    tracks = Track.objects.all().order_by('product_name')

    context = {
        'tracks' : tracks,
    }
    return render(request, 'tracker/dashboard.html', context)

@require_http_methods(["GET", "POST"])

def add_track(request):
    if request.method == 'POST':
        url = request.POST.get('url')
        target_price_str = request.POST.get('target_price')
        email = request.POST.get('email')

        try:
            target_price = Decimal(target_price_str)

            Track.objects.create(
                url=url, 
                target_price=target_price, 
                email=email,
                last_price=None
            )

            messages.success(request, "Rastreador adicionado com sucesso!")
            return redirect('dashboard')
        
        except IntegrityError:
            messages.error(request, "Erro: Esta URL já está sendo rastreada.")

        except Exception as e:
            messages.error(request, f"Erro ao adicionar: Verifique os dados. ({e})")

    return render(request, 'tracker/add_track.html')

@require_http_methods(["POST"])
def delete_track(request, track_id):
    track = get_object_or_404(Track, pk=track_id)
    track.delete()

    messages.success(request, "Rastreador excluído com sucesso!")
    return redirect('dashboard')
