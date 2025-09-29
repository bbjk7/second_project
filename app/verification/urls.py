from django.urls import path,re_path

from . import views

app_name = 'verification'
urlpatterns = [

    # path('', views.IndexView.as_view(), name='index'),
    #图形验证码
    re_path(r'^image_codes/(?P<uuid>[\w-]+)/$',views.ImageCodeView.as_view())
]