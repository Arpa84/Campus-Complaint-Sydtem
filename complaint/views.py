from django.shortcuts import render, redirect
from .models import Complaint

def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        category = request.POST.get('category')
        image = request.FILES.get('image') 
        anonymous = request.POST.get('anonymous') == 'on'

        
        Complaint.objects.create(
            title=title,
            description=description,
            category=category,
            image=image,
            is_anonymous=anonymous
        )
        return redirect('list')

    return render(request, 'home.html')

def complaint_list(request):
    data = Complaint.objects.all().order_by('-id')
    return render(request, 'list.html', {'data': data})