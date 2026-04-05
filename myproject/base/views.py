from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Sum
from django.db.models.functions import TruncMonth
import json
from .models import FinancialRecord, Category

@csrf_exempt
def records_list(request):
    if request.method=='GET':
        records=list(FinancialRecord.objects.values())
        return JsonResponse(records,safe=False)
    elif request.method=='POST':
        data=json.loads(request.body)
        record=FinancialRecord.objects.create(
            amount=data['amount'],
            type=data['type'],
            category_id=data.get('category'),
            date=data['date'],
            description=data.get('description',''),
            created_by_id=1  
        )
        return JsonResponse({'message':'Record created','id':record.id})
    
@csrf_exempt
def record_detail(request,id):
    try:
        record=FinancialRecord.objects.get(id=id)
    except FinancialRecord.DoesNotExist:
        return JsonResponse({'error':'Not found'},status=404)
    if request.method=='PUT':
        data=json.loads(request.body)
        record.amount=data.get('amount',record.amount)
        record.type=data.get('type',record.type)
        record.category_id=data.get('category',record.category_id)
        record.date=data.get('date',record.date)
        record.description=data.get('description',record.description)
        record.save()
        return JsonResponse({'message':'Updated'})
    elif request.method=='DELETE':
        record.delete()
        return JsonResponse({'message':'Deleted'})
    
def total_income(request):
    total=FinancialRecord.objects.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    return JsonResponse({'total_income':total})

def total_expense(request):
    total=FinancialRecord.objects.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    return JsonResponse({'total_expense':total})

def net_balance(request):
    income=FinancialRecord.objects.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
    expense=FinancialRecord.objects.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0
    return JsonResponse({'net_balance':income - expense})
    
def category_summary(request):
    data=FinancialRecord.objects.values('category__name') \
        .annotate(total=Sum('amount'))
    return JsonResponse(list(data),safe=False)

@csrf_exempt
def category_list(request):
    if request.method=='GET':
        categories=list(Category.objects.values())
        return JsonResponse(categories,safe=False)
    elif request.method=='POST':
        data=json.loads(request.body)
        category=Category.objects.create(name=data['name'])
        return JsonResponse({
            'message':'Category created',
            'id':category.id
        })
        
@csrf_exempt
def category_detail(request,id):
    try:
        category=Category.objects.get(id=id)
    except Category.DoesNotExist:
        return JsonResponse({'error':'Not found'},status=404)
    if request.method=='DELETE':
        category.delete()
        return JsonResponse({'message':'Deleted'})