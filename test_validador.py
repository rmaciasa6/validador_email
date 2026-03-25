import pytest
from validador import ValidadorEmail, validar_email

class TestValidadorEmail:
    
    @pytest.fixture
    def validador(self):
        return ValidadorEmail()
    
    def test_email_valido_simple(self, validador):
        """Prueba email válido simple"""
        assert validador.validar_simple("usuario@dominio.com") == True
    
    def test_email_valido_con_puntos(self, validador):
        """Prueba email con puntos en usuario y dominio"""
        assert validador.validar_simple("usuario.nombre@sub.dominio.com") == True
    
    def test_email_valido_con_guiones(self, validador):
        """Prueba email con guiones"""
        assert validador.validar_simple("usuario-nombre@dominio-site.com") == True
    
    def test_email_sin_arroba(self, validador):
        """Prueba email sin @"""
        assert validador.validar_simple("usuariodominio.com") == False
        
    def test_email_con_doble_arroba(self, validador):
        """Prueba email con múltiples @"""
        assert validador.validar_simple("usuario@@dominio.com") == False
    
    def test_email_longitud_minima(self, validador):
        """Prueba longitud mínima"""
        resultado = validador.validar("a@b.c")
        assert resultado["valido"] == True  # 5 caracteres
    
    def test_email_longitud_insuficiente(self, validador):
        """Prueba email muy corto"""
        resultado = validador.validar("a@b")
        assert resultado["valido"] == False
        assert "longitud mínima" in resultado["errores"][0]
    
    def test_email_sin_usuario(self, validador):
        """Prueba email sin usuario"""
        resultado = validador.validar("@dominio.com")
        assert resultado["valido"] == False
        assert "usuario" in resultado["errores"][0]
    
    def test_email_sin_dominio(self, validador):
        """Prueba email sin dominio"""
        resultado = validador.validar("usuario@")
        assert resultado["valido"] == False
        assert "dominio" in resultado["errores"][0]
    
    def test_email_extension_corta(self, validador):
        """Prueba email con extensión muy corta"""
        resultado = validador.validar("usuario@dominio.c")
        assert resultado["valido"] == False
        assert "extensión" in resultado["errores"][0]
    
    def test_funcion_simple(self):
        """Prueba la función simple"""
        assert validar_email("test@ejemplo.com") == True
        assert validar_email("test@ejemplo") == False

if __name__ == "__main__":
    pytest.main(["-v", "test_validador.py"])