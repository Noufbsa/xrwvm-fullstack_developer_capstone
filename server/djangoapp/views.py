# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...

from django.http import JsonResponse as _JR
from .models import CarMake, CarModel
from .carpopulate import initiate_cars

def get_cars(request):
    if CarMake.objects.count() == 0:
        initiate_cars()
    cars = [{"CarModel": c.name, "CarMake": c.car_make.name} for c in CarModel.objects.select_related('car_make')]
    return _JR({"CarModels": cars})

import requests as _rq

def get_dealerships(request, state="All"):
    url = "http://localhost:3030/fetchDealers" if state == "All" else "http://localhost:3030/fetchDealers/" + state
    try:
        dealers = _rq.get(url).json()
    except Exception:
        dealers = []
    return _JR({"status": 200, "dealers": dealers})
import json as _json; from django.contrib.auth import authenticate as _auth, login as _login; from django.views.decorators.csrf import csrf_exempt as _ce
def login_user2(request):
    d = _json.loads(request.body); u = d.get("userName"); user = _auth(username=u, password=d.get("password"))
    if user is not None: _login(request, user); return _JR({"userName": u, "status": "Authenticated"})
    return _JR({"userName": u})
login_user2 = _ce(login_user2)

from urllib.parse import quote as _q

def get_dealer_details(request, dealer_id):
    d = _rq.get("http://localhost:3030/fetchDealer/" + str(dealer_id)).json()
    return _JR({"status": 200, "dealer": d})

def _sent(t):
    try:
        return _rq.get("http://localhost:5000/analyze/" + _q(t)).json()["sentiment"]
    except Exception:
        return "neutral"

def get_dealer_reviews(request, dealer_id):
    revs = _rq.get("http://localhost:3030/fetchReviews/dealer/" + str(dealer_id)).json()
    for r in revs:
        r["sentiment"] = _sent(r.get("review", ""))
    return _JR({"status": 200, "reviews": revs})

from django.views.decorators.csrf import csrf_exempt as _csrf
@_csrf
def add_review(request):
    import requests as _rq
    from django.http import JsonResponse
    r = _rq.post("http://localhost:3030/insert_review", data=request.body, headers={"Content-Type": "application/json"})
    return JsonResponse(r.json())
