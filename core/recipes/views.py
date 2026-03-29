from django.shortcuts import render,redirect, get_object_or_404
from .models import *
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url = 'login_page')
def insert(request):
    if request.method == "POST": 
        data = request.POST
        try:
            recipes.objects.create(
                Recipes_name=data.get("Recipe_name"),
                Description = data.get('Desc'),
                image = request.FILES['image']
            )
            return redirect('menu')
        except Exception as e:
            context = {'error': 'Invalid image file. Please upload a valid image.'}
            return render(request,"recipe.html", context=context)

    return render(request,"recipe.html",context = {'data':request.POST})

@login_required(login_url = 'login_page')
def allrecipes(request):
    recipes_list = recipes.objects.all()
    return render(request, "allrecipes.html", context={'allrecipes': recipes_list})

@login_required(login_url = 'login_page')
def menu(req):

    allrecipes = recipes.objects.all()
    if not allrecipes.exists():
        messages.warning(req, "Nothing to Display")
    return render(req, "allrecipes.html",context={"allrecipes":allrecipes})

@login_required(login_url = 'login_page')
def details(request, id):
    recipe = get_object_or_404(recipes, id=id)
    recipe_views(id)
    return render(request, "details.html", context={'recipe': recipe})

@login_required(login_url = 'login_page')
def delete_recipe(request,id):
    queryset = recipes.objects.filter(id=id)
    queryset.delete()
    return redirect('menu')

@login_required(login_url = 'login_page')
def edit_recipe(request, id):
    try:
        recipe = recipes.objects.get(id = id)
    except Exception as e:
        context = {'error': 'Recipe do not exist.'}
        return render(request,"allrecipes.html", context=context)
        
    if request.method == "POST":
        data = request.POST
        try:
            recipe.Recipes_name = request.POST.get("Recipe_name")
            recipe.Description = request.POST.get("Desc")
            if 'image' in request.FILES:
                recipe.image = request.FILES['image']
            recipe.save()
            return redirect('details',id=id)
        
        except Exception as e:
            context = {'error': 'Invalid image file. Please upload a valid image.'}
            return render(request,"recipe.html", context=context)
        
    return render(request,"recipe.html",context = {'data':recipe})

def recipe_views(id):
    recipe = recipes.objects.get(id = id)
    recipe.views += 1
    recipe.save()
