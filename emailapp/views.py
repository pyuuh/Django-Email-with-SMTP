from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
import json

@csrf_exempt
def send_email_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            subject = data.get('subject', 'Test Email')
            message = data.get('message', 'Hello from Django!')
            recipient = data.get('recipient')

            if not recipient:
                return JsonResponse({'error': 'Recipient email is required.'}, status=400)

            send_mail(
                subject=subject,
                message=message,
                from_email=None,      # uses DEFAULT_FROM_EMAIL from settings
                recipient_list=[recipient],
                fail_silently=False,
            )

            return JsonResponse({'success': True, 'message': f'Email sent to {recipient}.'})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST method allowed.'}, status=405)