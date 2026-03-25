from validador import ValidadorEmail
import sys

def main():
    """Función principal interactiva"""
    validador = ValidadorEmail()
    
    print("=== VALIDADOR DE EMAILS ===")
    print("Ingresa emails para validar (escribe 'salir' para terminar)\n")
    
    while True:
        email = input("Email a validar: ").strip()
        
        if email.lower() == 'salir':
            print("¡Hasta luego!")
            break
        
        if not email:
            print("Por favor ingresa un email\n")
            continue
        
        resultado = validador.validar(email)
        
        if resultado["valido"]:
            detalles = validador.obtener_detalles(email)
            print(f"✅ ¡Email válido!")
            print(f"   Usuario: {detalles['usuario']}")
            print(f"   Dominio: {detalles['dominio']}")
            print(f"   Extensión: {detalles['extension']}")
        else:
            print(f"❌ Email inválido:")
            for error in resultado["errores"]:
                print(f"   • {error}")
        
        print()

if __name__ == "__main__":
    main()