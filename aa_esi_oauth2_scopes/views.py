"""
Views for the aa_esi_oauth2_scopes app
"""

# Django
from django.contrib.auth.decorators import login_required
from django.core.handlers.wsgi import WSGIRequest
from django.http import HttpResponse
from django.shortcuts import render


@login_required
def index(request: WSGIRequest) -> HttpResponse:
    """
    Index view

    :param request:
    :return:
    """

    return render(
        request=request,
        template_name="aa_esi_oauth2_scopes/index.html",
    )
