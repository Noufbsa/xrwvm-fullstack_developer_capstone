# Uncomment the imports before you add the code
# from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
# from . import views

app_name = 'djangoapp'
urlpatterns = [
    # # path for registration

    # path for login
    # path(route='login', view=views.login_user, name='login'),

    # path for dealer reviews view

    # path for add a review view

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

from django.urls import path as _p
from . import views as _v
urlpatterns += [_p('get_cars', _v.get_cars, name='getcars')]
urlpatterns += [_p('get_dealers', _v.get_dealerships, name='get_dealers'), _p('get_dealers/<str:state>', _v.get_dealerships, name='get_dealers_by_state')]
urlpatterns += [_p('login', _v.login_user2, name='login')]
urlpatterns += [_p('dealer/<int:dealer_id>', _v.get_dealer_details), _p('reviews/dealer/<int:dealer_id>', _v.get_dealer_reviews)]
urlpatterns += [_p('add_review', _v.add_review, name='add_review')]
