from django.urls import path
from . import views

urlpatterns = [
    path('records/',views.records_list,name='records_list'),
    path('records/<int:id>/',views.record_detail,name='record_detail'),
    path('summary/income/',views.total_income,name='total_income'),
    path('summary/expense/',views.total_expense,name='total_expense'),
    path('summary/net/',views.net_balance,name='net_balance'),
    path('summary/category/',views.category_summary,name='category_summary'),
    path('categories/',views.category_list),
    path('categories/<int:id>/',views.category_detail),
]