from django.shortcuts import render
def home(request):
      return render(request, 'home.html')
  
def course_detail(request, name):
      return render(request, 'course_detail.html', {'course': name})
  
def about(request):
      return render(request, 'about.html')
  
def contact(request):
      return render(request, 'contact.html')

# Create your views here.
