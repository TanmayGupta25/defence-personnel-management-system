from django.shortcuts import render, redirect, get_object_or_404

import personnel
from .models import Personnel, Posting

def add_personnel(request):
    if request.method == "POST":
        Personnel.objects.create(
            name=request.POST.get('name'),
            military_rank=request.POST.get('military_rank'),
            branch=request.POST.get('branch'),
            date_of_joining=request.POST.get('date_of_joining'),
            status=request.POST.get('status')
        )
        return redirect('list_personnel')
    return render(request, 'personnel/add_personnel.html')

def list_personnel(request):
    personnel = Personnel.objects.all()
    return render(request, 'personnel/list_personnel.html', {
        'personnel': personnel
    })

def edit_personnel(request, id):
    personnel = get_object_or_404(Personnel, personnel_id=id)
    if request.method == "POST":
        personnel.name = request.POST.get('name')
        personnel.military_rank = request.POST.get('military_rank')
        personnel.branch = request.POST.get('branch')
        personnel.date_of_joining = request.POST.get('date_of_joining')
        personnel.status = request.POST.get('status')
        personnel.save()
        return redirect('list_personnel')
    return render(request, 'personnel/edit_personnel.html', {
        'personnel': personnel
    })

def delete_personnel(request, id):
    personnel = get_object_or_404(Personnel, personnel_id=id)
    personnel.delete()
    return redirect('list_personnel')

def landing_page(request):
    return render(request, 'landing.html')

def personnel_detail(request, personnel_id):
    personnel = get_object_or_404(Personnel, personnel_id=personnel_id)

    postings = Posting.objects.filter(
        personnel=personnel
    ).order_by('-start_date')

    latest_posting = postings.first()

    context = {
        'personnel': personnel,
        'latest_posting': latest_posting,
        'postings': postings
    }

    return render(request, 'personnel_detail.html', context)

def update_status(request, personnel_id):
    if request.method == "POST":
        new_status = request.POST.get("status")

        Personnel.objects.filter(
            personnel_id=personnel_id
        ).update(status=new_status)

    return redirect('personnel_detail', personnel_id=personnel_id)



