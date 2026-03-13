from django.shortcuts import render
from .models import chaivariety, Store
from django.shortcuts import get_object_or_404
from .forms import chaivarietyForm
# Create your views here.
def all_django(request):
    chais=chaivariety.objects.all()
    return render(request, 'subdjango/all_subdjango.html', {'chais': chais})

def detail(request, chai_id):
    chai=get_object_or_404(chaivariety, pk=chai_id)
    return render(request, 'subdjango/detail.html', {'chai': chai})

def stores(request):
    stores=None
    if request.method =='POST':
        form=chaivarietyForm(request.POST)
        if form.is_valid():
            selected_chai=form.cleaned_data['chai_varity']
            stores=Store.objects.filter(chaivarities=selected_chai)
    else:
        form=chaivarietyForm()
    return render(request, 'subdjango/stores.html', {'stores': stores, 'form': form})