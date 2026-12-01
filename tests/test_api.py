#free_user_3LcDiPCRP33JWwthbRPNtqJY7C5   GETreqres.in/api/users?page=2  GETreqres.in/api/collections/products/recordsñ
import requests
import pytest
import pytest_check as check


def test_obtener_usuario(base_url, headers):
    
    url = f"{base_url}/users/2"
    
    response = requests.get(url, headers=headers)

    # NIVEL 1: Código 200
    check.equal(response.status_code, 200, f"Error: Código esperado es 200, el obtenido es {response.status_code}")
    
    # NIVEL 2: Headers
    check.is_in("application/json", response.headers["Content-Type"], "Error: El Content-Type no es JSON")

    # NIVEL 3: Estructura
    data = response.json()
    
    # El json completo es un diccionario
    check.is_true(isinstance(data, dict), "Error: El JSON no es un diccionario")
    check.is_in("data", data, "Error: Falta la llave 'data'")

    # El valor de data es un diccionario que contiene los detalles del usuario
    check.is_true(isinstance(data["data"], dict), "Error: 'data' no es un diccionario")
    check.is_in("id", data["data"], "Error: Falta el campo 'id'")
    check.is_in("email", data["data"], "Error: Falta el campo 'email'")

    # NIVEL 4: Datos del usuario 
    check.equal(data["data"]["id"], 2, "Error: El ID no es 2")
    check.equal(data["data"]["email"], "janet.weaver@reqres.in", "Error: El email no coincide")

    # NIVEL 5 DE VALIDACION : Tiempo de respuesta
    check.is_true(response.elapsed.total_seconds() < 2, "Error: La respuesta tardó 2 segundos o más")


def test_crear_usuario(base_url, headers):
    
    url = f"{base_url}/users"

    usuario = {
        "name": "morpheus",
        "first_name": "morpheus",
        "last_name": "morpheus",
        "email": "morpheus@reqres.in"
    }

    response = requests.post(url, headers=headers, json=usuario)

    # NIVEL 1: Código 201
    check.equal(response.status_code, 201, f"Error: Código esperado es 201, el obtenido es {response.status_code}")
    
    # NIVEL 2: Headers
    check.is_in("application/json", response.headers["Content-Type"], "Error: El Content-Type no es JSON")

    # NIVEL 3: Estructura
    data = response.json()
    check.is_in("email", data, "Error: Falta el email en la respuesta")
    check.is_in("id", data, "Error: Falta el ID en la respuesta")
    check.is_in("last_name", data, "Error: Falta el apellido en la respuesta")

    # NIVEL 4: Contenido 
    check.equal(data["email"], usuario["email"], "Error: El email de respuesta no coincide con el enviado")
    check.equal(data["last_name"], usuario["last_name"], "Error: El apellido de respuesta no coincide")
    check.is_not_none(data["id"], "Error: El ID devuelto es nulo")

    # NIVEL 5 DE VALIDACION : Tiempo de respuesta
    check.is_true(response.elapsed.total_seconds() < 2, "Error: La respuesta tardó 2 segundos o más")



def test_eliminar_usuario(base_url, headers): 
    
    url = f"{base_url}/users/2"

    response = requests.delete(url, headers=headers)

    # NIVEL 1: Status Code 
    check.equal(response.status_code, 204, f"Error: Código esperado 204, obtenido {response.status_code}")

    # NIVEL 2: Headers
    check.is_not_in("Content-Type", response.headers, "Error: El header Content-Type no debería estar presente")

    # NIVEL 3 Y 4: Estructura y contenido
    check.equal(len(response.content), 0, "Error: El cuerpo de la respuesta no está vacío")

    # NIVEL 5 DE VALIDACION : Tiempo de respuesta
    check.is_true(response.elapsed.total_seconds() < 2, "Error: La respuesta tardó 2 segundos o más")