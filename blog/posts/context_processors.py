def categories(request):
   categories = [
    "Programming",
    "Food",
    "Travel",
    ]
   return {'categories':categories} # context_processors available in all templates 