from dataclasses import dataclass
import re
from typing import Dict, Tuple

@dataclass
class User:
    username: str
    email: str
    password: str  

USERS: Dict[str, User] = {}     #usuario    
LOCKED: Dict[str, int] = {}     #intentos fallidos
MAX_INTENTOS = 3                #al intento 3 da error

#validacion
def password_valida(pw: str) -> bool:
    if len(pw) < 8: return False
    if not re.search(r'[A-Z]', pw): return False
    if not re.search(r'\d', pw): return False
    return True

def username_disponible(username: str) -> bool:
    return username not in USERS

def email_disponible(email: str) -> bool:
    return all(u.email.lower() != email.lower() for u in USERS.values())

# registro/login
def registrar(username: str, email: str, password: str) -> Tuple[bool, str]:
    if not username or not email or not password:
        return False, "Faltan datos. po"
    if not username_disponible(username):
        return False, "El nombre de usuario ya existe."
    if not email_disponible(email):
        return False, "El correo ya está registrado."
    if not password_valida(password):
        return False, "La contraseña no cumple los requisitos."
    USERS[username] = User(username=username, email=email, password=password)
    LOCKED.pop(username, None)
    return True, "Usuario registrado correctamente."

def login(username: str, password: str) -> Tuple[bool, str]:
    # muchos intentos bloqueo
    if LOCKED.get(username, 0) >= MAX_INTENTOS:
        return False, "Clave bloqueada"
    u = USERS.get(username)
    # credenciales invalidas + sumas
    if not u or u.password != password:
        LOCKED[username] = LOCKED.get(username, 0) + 1
        if LOCKED[username] >= MAX_INTENTOS:
            return False, "Clave bloqueada"
        restantes = MAX_INTENTOS - LOCKED[username]
       
        return False, f"Credenciales inválidas. Intentos restantes: {restantes}"
    # credenciales correctas
    LOCKED[username] = 0
    return True, "Bienvenido"

# para desbloquear usuario LOCKED["nombre_usuario"]=0
