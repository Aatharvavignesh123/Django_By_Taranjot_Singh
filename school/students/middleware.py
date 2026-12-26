from django.http import HttpResponse

def CustomFunctionMiddleware(get_response):
    
    print('one time conf')
    
    def middleware(request):
        print("Executed CF before the view")
        
        response = HttpResponse("Response from Function based middleware ")
        
        print("Executed after the view")
        
        return response
    return middleware

class CustomClassMiddleware:
     
    def __init__(self,get_response):
        self.get_response = get_response
        
    
    print('one time conf')
    
    def __call__(self,request):
        print("Executed before the view")
        
        # response = self.get_response(request)
        response = HttpResponse("Response from class based middleware ")
        print(request.path)
        if request.path == "/students/get/":
            print("get view is called ")
        print("Executed after the view")
        
        return response
    