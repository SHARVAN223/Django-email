from django.shortcuts import render,redirect
from django.http import  HttpResponse,JsonResponse

import random

from django.core.mail import send_mail
# Create your views here.


def landing(req):
    return render(req ,'landing.html')

def send_otp(req):
    if req.method == 'POST':
        e = req.POST.get('email')
        otp = random.randint(111111, 999999)
        req.session['email'],req.session['otp'] = e,otp
        send_mail('OTP from Django app',
                   f' your otp is{otp}',
                    'sharvan70458@gmail.com',
                    [e],
                 fail_silently=False)
        return HttpResponse("send otp sucessful")