from django.shortcuts import render, get_object_or_404
from .models import Story, Main_banner, Movies, Yili
# login_required
from django.contrib.auth.decorators import login_required
def splash(request):
    return render(request, 'splash.html')



def home(request):
    story = Story.objects.all()
    main_banner = Main_banner.objects.all()

    # Barcha kinolar
    movies = Movies.objects.all()

    # Bazadagi barcha yillar
    years = Yili.objects.all()

    # URL orqali kelgan yilni olish
    yil_id = request.GET.get('yil')

    # Agar yil tanlangan bo'lsa, kinolarni filter qilish
    if yil_id:
        movies = movies.filter(yil_id=yil_id)

    return render(request, 'home.html', {
        'story': story,
        'main_banner': main_banner,
        'movies': movies,
        'years': years,
    })


def navigation(request):
    story = Story.objects.all()
    return render(request, 'navigation.html', {'story': story})


def detail_view(request, id):
    movies = Movies.objects.get(id=id)
    return render(request, "detail_view.html", {"movies": movies})