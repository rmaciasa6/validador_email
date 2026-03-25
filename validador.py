import re
from typing import Dict, Tuple

class ValidadorEmail:
    """Clase para validar direcciones de correo electrónico"""
    
    # Constantes de validación
    LONGITUD_MINIMA = 6
    LONGITUD_MAXIMA = 254
    
    def __init__(self):
        # Patrón regex para validar formato de email
        self.patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    def validar(self, email: str) -> Dict[str, any]:
        """
        Valida una dirección de correo electrónico
        
        Args:
            email: Dirección de email a validar
            
        Returns:
            Diccionario con resultado de validación
        """
        resultado = {
            "valido": False,
            "errores": [],
            "email": email
        }
        
        # Validar que el email no esté vacío
        if not email or email.strip() == "":
            resultado["errores"].append("El email no puede estar vacío")
            return resultado
        
        email = email.strip()
        
        # Validar longitud mínima
        if len(email) < self.LONGITUD_MINIMA:
            resultado["errores"].append(f"El email debe tener al menos {self.LONGITUD_MINIMA} caracteres")
        
        # Validar longitud máxima
        if len(email) > self.LONGITUD_MAXIMA:
            resultado["errores"].append(f"El email no puede exceder los {self.LONGITUD_MAXIMA} caracteres")
        
        # Validar presencia de @
        if '@' not in email:
            resultado["errores"].append("El email debe contener el símbolo @")
        
        # Validar que no haya múltiples @
        if email.count('@') > 1:
            resultado["errores"].append("El email no puede tener múltiples @")
        
        # Separar usuario y dominio
        if '@' in email and email.count('@') == 1:
            usuario, dominio = email.split('@')
            
            # Validar que usuario no esté vacío
            if len(usuario) == 0:
                resultado["errores"].append("La parte del usuario no puede estar vacía")
            
            # Validar que dominio no esté vacío
            if len(dominio) == 0:
                resultado["errores"].append("La parte del dominio no puede estar vacía")
            
            # Validar formato del dominio
            if '.' not in dominio:
                resultado["errores"].append("El dominio debe contener un punto")
            
            # Validar extensión del dominio (mínimo 2 caracteres después del último punto)
            partes_dominio = dominio.split('.')
            if len(partes_dominio[-1]) < 2:
                resultado["errores"].append("La extensión del dominio debe tener al menos 2 caracteres")
        
        # Validar formato con regex
        if not re.match(self.patron_email, email):
            resultado["errores"].append("El formato del email no es válido")
        
        # Determinar si el email es válido
        resultado["valido"] = len(resultado["errores"]) == 0
        
        return resultado
    
    def validar_simple(self, email: str) -> bool:
        """Versión simplificada que solo devuelve True/False"""
        return self.validar(email)["valido"]
    
    def obtener_detalles(self, email: str) -> Dict[str, any]:
        """Obtiene detalles del email si es válido"""
        if self.validar_simple(email):
            usuario, dominio = email.split('@')
            return {
                "usuario": usuario,
                "dominio": dominio,
                "extension": dominio.split('.')[-1],
                "es_valido": True
            }
        return {"es_valido": False}


# Función independiente para uso rápido
def validar_email(email: str) -> bool:
    """Función rápida para validar un email"""
    validador = ValidadorEmail()
    return validador.validar_simple(email)


# Ejemplo de uso
if __name__ == "__main__":
    validador = ValidadorEmail()
    
    # Ejemplos de prueba
    emails_prueba = [
        "usuario@dominio.com",
        "usuario@dominio",  # Inválido - falta extensión
        "usu@dom.com",
        "usuario@",  # Inválido - falta dominio
        "@dominio.com",  # Inválido - falta usuario
        "usuario@dominio.c",  # Inválido - extensión muy corta
        "usuario@dominio.co.uk",
        "usuario@sub.dominio.com",
        "a@b.c",  # Válido pero corto
        "usuario",  # Inválido - falta @
    ]
    
    print("=== VALIDADOR DE EMAILS ===\n")
    
    for email in emails_prueba:
        resultado = validador.validar(email)
        estado = "✅ VÁLIDO" if resultado["valido"] else "❌ INVÁLIDO"
        print(f"{estado}: {email}")
        if not resultado["valido"]:
            for error in resultado["errores"]:
                print(f"  → {error}")
        print()