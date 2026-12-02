import string

import random

from django.core.mail import EmailMultiAlternatives

from django.template.loader import render_to_string

from django.conf import settings

def generate_password():

    password = ''.join(random.choices(string.ascii_letters+string.digits,k=8))

    return password

