# views.py
from lab09 import renderers   # importas tu renderers.py

#enviar gmail
from django.core.mail import send_mail
from django.shortcuts import render
from django.http import HttpResponse

def enviar_email(request):
    if request.method == 'POST':
        send_mail(
            subject='Correo desde Django',
            message='Hola, este email fue enviado desde Django!',
            from_email='dmendozat@unsa.edu.pe',
            recipient_list=['mendozatacodavid@gmail.com'],
            fail_silently=False,
        )
        return HttpResponse("Email enviado")
    return render(request, 'email.html')

def pdf_reporte(request):
    return renderers.render_to_pdf('pdfs/reporte.html')