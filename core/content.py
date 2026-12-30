"""Approved gym details. Empty values show as 'To be confirmed'."""
GYM = {
    'hours': 'Mon-Sat 6:00 AM to 10:00 PM  & Sun 8:00 AM to 8:00 PM',
    'address': '3rd Floor, Panchmukhi Complex, near Post Office, Patan',
    'phone': '+919428943661',
    'email': 'info@gainzfit.com',
}


def gym(request):
    return {'gym': GYM}
