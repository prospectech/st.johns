from django.shortcuts import render
from .models import Material
def home(request):
    return render(request, 'main/index.html')
def staff(request):
    return render(request, 'main/staff.html')
def school(request):
    return render(request, 'main/school.html')
def gallery(request):
    return render(request, 'main/gallery.html')
def materials(request):
    query = request.GET.get('q')
    materials = Material.objects.all()

    if query:
        materials = materials.filter(title__icontains=query) | materials.filter(description__icontains=query)

    videos = materials.filter(category='video')
    notes = materials.filter(category='note')
    past_papers = materials.filter(category='past_paper')

    return render(request, 'main/materials.html', {
        'videos': videos,
        'notes': notes,
        'past_papers': past_papers
    })
def about(request):
    return render(request, 'main/about.html')