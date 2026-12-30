Django Official Documentation:

https://docs.djangoproject.com/en/6.0/

General: FAQ about Django.

https://docs.djangoproject.com/en/6.0/faq/general/

python -m django startproject myproject
python manage.py runserver 1313 -> port

https://docs.djangoproject.com/en/6.0/topics/http/urls/

https://docs.djangoproject.com/en/6.0/topics/http/views/

https://docs.djangoproject.com/en/6.0/ref/request-response/

https://docs.djangoproject.com/en/6.0/ref/templates/language/

https://docs.djangoproject.com/en/https://docs.djangoproject.com/en/6.0/ref/templates/language//ref/templates/builtins/

python manage.py makemigrations
To see the sql query -> python manage.py sqlmigrate <appname->posts> <initial migration number -> 0001>
python manage.py showmigrations

from students.models import Student 
Students.objects.get(id=1)
Students.objects.all()
Students.objects.all().order_by('-id')
Students.objects.all().order_by('id')
data = Students.objects.filter(student_class=12) & Students.objects.filter(age=18)
data = Students.objects.filter(student_class=12) | Students.objects.filter(age=18)
from django.db.models import Q
Students.objects.filter(Q(student_class=12) & Q(age=18))
Students.objects.filter(Q(student_class=12) | Q(age=18))
Students.objects.filter(~Q(name='Neha'))

Students.objects.all()[:2]
Students.objects.all()[2:5]

Students.objects.all().order_by('id')[:4]
Students.objects.all().order_by('-id')[:4]

from django.db import connection
connection.queries

Field Lookups :

Students.objects.filter(age__gte=18)
Students.objects.filter(age__lte=18)
Students.objects.filter(age__lt=18)
Students.objects.filter(age__gt=18)
Students.objects.filter(name__istartswith='s')
Students.objects.filter(name__istartswith='s')[0].name
Students.objects.filter(name__istartswith='s')[1].name
Students.objects.filter(id__in[1,3,4])

all_students = Students.objects.all()
allstudents.update(name="Student")

Students.objects.filter(age__gte=18).update(name='Adult')
# error
Students.objects.get(id=1).update(name='Like')
# not error
Students.objects.filter(id=2).update(name='Adult')

# deleting single and multiple rows 
d1 = Students.objects.get(id=1)
d1.delete()

d2 = Students.objects.filter(age__gte=18)
d2.delete()

# Aggregation 
from django.db.models import Avg 
all_students = Students.objects.all()
all_students.aggregate(Avg('age'))
# output {'age__avg': 15.0}

from django.db.models import Max, Min, Sum
Students.objects.filter(age__gte=18).aggregate(Max('age'))
# output {'age__max': 20}

Students.objects.aggregate(Max('age'))
# output {'age__max': 20}

Students.objects.aggregate(Max('age'))['age__max']
# output 20

all_students.aggregate(min=Min('age'))
# output {'min' : 10}

all_students.aggregate(min=Min('age'),max=Max('age'))
# output {'min' : 10, 'max': 20 }


https://docs.djangoproject.com/en/6.0/topics/db/models/

https://docs.djangoproject.com/en/6.0/ref/models/fields/

https://docs.djangoproject.com/en/6.0/ref/models/querysets/

https://docs.djangoproject.com/en/6.0/topics/migrations/

https://docs.djangoproject.com/en/6.0/ref/contrib/admin/

https://docs.djangoproject.com/en/6.0/topics/forms/

https://docs.djangoproject.com/en/6.0/ref/forms/fields/

https://docs.djangoproject.com/en/6.0/ref/forms/widgets/#built-in-widgets

https://docs.djangoproject.com/en/6.0/topics/forms/modelforms/

https://docs.djangoproject.com/en/6.0/ref/request-response/#django.http.HttpRequest.COOKIES

https://docs.djangoproject.com/en/6.0/ref/request-response/#django.http.HttpResponse.set_cookie

https://docs.djangoproject.com/en/6.0/ref/request-response/#django.http.HttpResponse.delete_cookie

https://docs.djangoproject.com/en/6.0/ref/request-response/#django.http.HttpResponse.flush

https://docs.djangoproject.com/en/6.0/topics/http/sessions/

https://docs.djangoproject.com/en/6.0/topics/auth/

https://docs.djangoproject.com/en/6.0/topics/auth/default/

https://docs.djangoproject.com/en/6.0/topics/db/examples/

https://docs.djangoproject.com/en/6.0/topics/http/file-uploads/

https://docs.djangoproject.com/en/6.0/topics/files/