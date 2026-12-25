# def CustomFunctionMiddleware(get_response):
    
#     print('one time conf')
    
#     def middleware(request):
#         print("Executed before the view")
        
#         response = get_response(request)
        
#         print("Executed after the view")
        
#         return response
#     return middleware

class CustomClassMiddleware:
     
    def __init__(self,get_response):
        self.get_response = get_response
        
    
    print('one time conf')
    
    def __call__(self,request):
        print("Executed before the view")
        
        response = self.get_response(request)
        
        print("Executed after the view")
        
        return response
    