from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from .store import registrar, login as login_store

#pag inicio
def home(request: HttpRequest) -> HttpResponse:
    ctx = {"usuario": request.session.get("usuario")}
    return render(request, "home.html", ctx)

# validacion, redirige al login
def register_view(request: HttpRequest) -> HttpResponse:
    msg = ""
    if request.method == "POST":
        username = request.POST.get("username","").strip()
        email = request.POST.get("email","").strip()
        pw = request.POST.get("password","")
        pw2 = request.POST.get("password2","")
        if pw != pw2:
            msg = "Las contraseñas no coinciden."
        else:
            ok, msg = registrar(username, email, pw)
            if ok:
                return redirect("login")
    return render(request, "register.html", {"msg": msg})

# iniciar sesion
def login_view(request: HttpRequest) -> HttpResponse:
    msg = ""
    if request.method == "POST":
        username = request.POST.get("username","").strip()
        pw = request.POST.get("password","")
        ok, texto = login_store(username, pw)
        msg = texto
        if ok:
            request.session["usuario"] = username
            request.session.modified = True
            return redirect("welcome")
    return render(request, "login.html", {"msg": msg})

# inicio de sesion correcta
def welcome_view(request: HttpRequest) -> HttpResponse:
    usuario = request.session.get("usuario")
    if not usuario:
        return redirect("login")
    return render(request, "welcome.html", {"usuario": usuario, "flash": "Bienvenido"})

# cierre de sesion y redirige al login
def logout_view(request: HttpRequest) -> HttpResponse:
    request.session.pop("usuario", None)
    return redirect("login")
