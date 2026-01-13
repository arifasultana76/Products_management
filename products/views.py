from django.shortcuts import render,redirect

from products.models import *

def home_page(req):
    return render(req,'home.html')

def product_list(req):
    product_data= ProductModel.objects.all()
    context={
        'product': product_data
    }
    return render(req,'productlist.html',context)



def add_product(req):
    if req.method=="POST":
        Name=req.POST.get('name')
        Description=req.POST.get('description')
        Price=req.POST.get('price')
        Product_image=req.FILES.get('product_image')
        Production_date=req.POST.get('production_date')
        Created_at=req.POST.get('created_at')
        
        ProductModel.objects.create(
            name=Name,
            description=Description,
            price=Price,
            product_image=Product_image,
            production_date=Production_date,
            created_at=Created_at,
            
        ).save()
        return redirect('productlist')
    return render(req,'addproduct.html')


def update_product(req, id):
    product_data = ProductModel.objects.get(id=id)

    if req.method == "POST":
        product_data.name = req.POST.get('name')
        product_data.description = req.POST.get('description')
        product_data.price = req.POST.get('price')

        if req.FILES.get('product_image'):
            product_data.product_image = req.FILES.get('product_image')

        product_data.production_date = req.POST.get('production_date')
        product_data.created_at = req.POST.get('created_at')
        product_data.save()

        return redirect('productlist')

    return render(req,'updateproduct.html',{'product': product_data})



def delete_product(req,id):
    
    ProductModel.objects.get(id=id).delete()
    
    return redirect('productlist')







    
    
  
    





        



