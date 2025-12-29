from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}

def get_recipe(request, dish):
    servings = request.GET.get('servings')
    print('servings: ', servings)
    my_dict = DATA[dish].copy()
    print(DATA[dish])
    for key in my_dict:
        if servings:
            my_dict[key] = float(my_dict[key]) * float(servings)
    context = {
        'recipe': my_dict
    }
    return render(request, 'calculator/index.html', context)

