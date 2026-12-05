from django.shortcuts import render, redirect
from .forms import FeedbackForm
# Импорты для регистрации:
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic
from .forms import RegisterForm

def index(request):
    return render(request, 'index.html')

def contacts_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = FeedbackForm()
    
    return render(request, 'contacts.html', {'form': form})

# Класс для регистрации:
class RegisterView(generic.CreateView):
    form_class = RegisterForm
    success_url = reverse_lazy('login')
    template_name = 'registration/register.html'