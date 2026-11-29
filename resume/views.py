from django.shortcuts import render
def home(request):
    return render(request, 'resume/index.html')

def about(request):
    return render(request, 'resume/information/about_me.html')