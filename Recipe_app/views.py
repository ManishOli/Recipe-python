from django.http import HttpResponseRedirect
from django.shortcuts import render

from Recipe_app.models import Recipe

# Create your views here.
def Recipe_list(request):

    query=request.GET.get('q')
    if query:
       posts=Recipe.objects.filter(name__icontains=query) | Recipe.objects.filter(category__icontains=query)
    else:
       posts=Recipe.objects.all()
    return render(request,"recipe_list.html",{"posts":posts, "query":query})
                  

def Recipe_detail(request, pk):
    recipe = Recipe.objects.get(pk=pk)
    return render(request, 'recipe_detail.html', {'recipe': recipe})



def Recipe_create(request):
    if request.method=="GET":
        return render(request,"create_recipe.html")
    else:
        Recipe.objects.create(
            name=request.POST.get("name"),
            category=request.POST.get("category"),
            ingredients=request.POST.get("ingredients"),
            steps=request.POST.get("steps"),

        )
        return HttpResponseRedirect("/")


def delete_recipe(request,pk):
    post=Recipe.objects.get(pk=pk)
    post.delete()
    return HttpResponseRedirect("/")


def Update_recipe(request,pk):
    if request.method=="GET":
        post=Recipe.objects.get(pk=pk)
        return render(request,"update_recipe.html",{"post":post},)
    else:
        post=Recipe.objects.get(pk=pk)
        post.name=request.POST.get("name")
        post.category = request.POST.get("category")
        post.ingredients = request.POST.get("ingredients")
        post.steps = request.POST.get("steps")
        post.save()
        return HttpResponseRedirect("/")
    

