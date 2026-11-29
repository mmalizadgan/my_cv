from django.shortcuts import render

profile = {
    "first_name": "Mohammad Mahdi",
    "last_name": "Alizadgan",
    "email": "mmalizadgann@gmail.com",
    "github": "https://github.com/mmalizadgan"
}

def home(request):
    return render(request, 'resume/index.html',profile)

def about(request):
    return render(request, 'resume/information/about_me.html', profile)