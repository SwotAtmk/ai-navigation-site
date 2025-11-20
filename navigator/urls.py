from django.urls import path, re_path
from . import views

app_name = 'navigator'

urlpatterns = [
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    re_path(r'^category/(?P<slug>[\w-]+)/$', views.category_detail, name='category_detail'),
    re_path(r'^tool/(?P<slug>[\w-]+)/$', views.tool_detail, name='tool_detail'),
    re_path(r'^tag/(?P<slug>[\w-]+)/$', views.tag_detail, name='tag_detail'),
]
