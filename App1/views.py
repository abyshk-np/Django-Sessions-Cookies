from django.shortcuts import render
from django.http import HttpResponse


def set_session(request):
    request.session['username']='abishek'
    request.session['course']='Django full course'
    return HttpResponse('session data saved')


def get_session(request):
    username=request.session.get('username','guest')
    course=request.session.get('course','Not enrolled')
    return HttpResponse(f"welcome {username} you are enrolled in {course}")


def delete_session(request):
    request.session.flush()
    return HttpResponse('All session data deleted')



# for cookies
def set_cookies(request):
    response=HttpResponse("Cookie set successfully")
    response.set_cookie('username','Abishek', max_age=60*60*24) #cookie valid for 1 day
    response.set_cookie('course','Django',max_age=60*60*24)
    return response

def get_cookies(request):
    username=request.COOKIES.get('username','guest')
    course=request.COOKIES.get('course','no course selactes')
    if 'username' in request.COOKIES:
        return HttpResponse(f"username:{username},course:{course}")
    else:
        return HttpResponse("No cookies found")
    
def delete_cookies(request):
    response=HttpResponse("Cookies deleted successfully")
    response.delete_cookie('username')  
    response.delete_cookie('course')
    return response

