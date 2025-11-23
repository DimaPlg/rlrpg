from django.shortcuts import render

def main_page(request):
    return render(request, 'html_pages/main_page.html')