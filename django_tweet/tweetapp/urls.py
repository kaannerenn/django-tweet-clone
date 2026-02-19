from django.urls import path
from . import views

app_name="tweetapp"

urlpatterns = [
    path('',views.listtweet,name='listtweet'), # asdads.com/tweetapp/
    path('addtweet/',views.addtweet,name='addtweet'), # asdasd.com/tweetapp/addtweet/
    path('addtweet_byform',views.addtweet_byform,name="addtweet_byform"), #asdads.com/tweetapp/addtweet_byform/
    path('addtweet_bymodelform',views.addtweet_bymodel,name="addtweet_bymodelform"),#asdads.com/tweetapp/addtweet_bymodelform/
    path("signup/",views.SignUpView.as_view(),name="signup"),
    path("deletetweet/<int:id>",views.deletetweet,name="deletetweet")
]