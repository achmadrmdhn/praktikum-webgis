from django.urls import path
from . import views, view_peta

urlpatterns = [
    path('welcome/', views.welcome, name='welcome'),
    path('petasatu/', view_peta.petasatu, name='petasatu'),
    path('petadua/', view_peta.petadua, name='petadua'),
    path('provinsi/', view_peta.peta_provinsi, name='provinsi'),
    path('petaindonesia/provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
    path('petani_jawa/', view_peta.petani_jawa, name='petani_jawa'),
    path('petaindonesia/petani_jawa/', view_peta.petani_jawa, name='peta_petani_jawa'),
]