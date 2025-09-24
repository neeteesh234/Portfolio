from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import ContactMessage
# from .forms import ContactForm
import json

def test(request):
    return render(request, 'test.html')

def login(request):
    return render(request, 'login.html')

def signup(request):
    return render(request, 'signup.html')


def index(request):
    return render(request, 'index.html')

@csrf_exempt
@require_POST
def contact_api(request):
    try:
        data = json.loads(request.body)
        name = data.get('name')
        email = data.get('email')
        message = data.get('message')

        if not all([name, email, message]):
            return JsonResponse({'error': 'All fields are required'}, status=400)

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        return JsonResponse({'message': 'Message received successfully'}, status=200)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid data format'}, status=400)
    except Exception as e:
        print(f"Error: {str(e)}")
        return JsonResponse({'error': 'An error occurred'}, status=500)
    

#  Contact form view
def contact_view(request):
    success = False

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=message
            )
            success = True

    return render(request, 'portfolio_app/contact.html', {'success': success})
    