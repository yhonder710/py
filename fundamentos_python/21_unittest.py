"""
FUNDAMENTO 21: Testing (Pruebas)
================================
unittest, pytest (estilo), assert, mocking, coverage.
"""

# ============================
# P R U E B A S   C O N   A S S E R T
# ============================

# La forma más básica: assert
def sumar(a, b):
    return a + b

assert sumar(2, 3) == 5
assert sumar(-1, 1) == 0
assert sumar(0, 0) == 0
# assert sumar(2, 2) == 5  # AssertionError!

# ============================
# U N I T T E S T
# ============================

import unittest

def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir por cero")
    return a / b

class TestMatematicas(unittest.TestCase):
    
    def setUp(self):
        """Se ejecuta antes de cada test."""
        self.a = 10
        self.b = 5
    
    def tearDown(self):
        """Se ejecuta despues de cada test."""
        pass
    
    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)
        self.assertEqual(sumar(-1, 1), 0)
        self.assertNotEqual(sumar(2, 2), 5)
    
    def test_dividir(self):
        self.assertEqual(dividir(10, 2), 5)
        self.assertAlmostEqual(dividir(1, 3), 0.3333333, places=6)
    
    def test_dividir_por_cero(self):
        with self.assertRaises(ValueError):
            dividir(10, 0)
    
    def test_con_setUp(self):
        self.assertEqual(sumar(self.a, self.b), 15)

# --- Asserts comunes en unittest ---
# assertEqual(a, b)           a == b
# assertNotEqual(a, b)        a != b
# assertTrue(x)               bool(x) is True
# assertFalse(x)              bool(x) is False
# assertIs(a, b)              a is b
# assertIsNot(a, b)           a is not b
# assertIsNone(x)             x is None
# assertIsNotNone(x)          x is not None
# assertIn(a, b)              a in b
# assertNotIn(a, b)           a not in b
# assertIsInstance(a, b)      isinstance(a, b)
# assertRaises(exc, fun, *args)
# assertAlmostEqual(a, b)     round(a-b, 7) == 0
# assertGreater(a, b)         a > b
# assertLess(a, b)            a < b

# --- Skip tests ---
class TestSkip(unittest.TestCase):
    
    def test_normal(self):
        self.assertEqual(1, 1)
    
    @unittest.skip("Motivo: no implementado")
    def test_skip(self):
        pass
    
    @unittest.skipIf(True, "Condicional")
    def test_skip_if(self):
        pass

# --- Mock (simular dependencias) ---
from unittest.mock import Mock, patch

def obtener_usuario(api):
    """Obtiene usuario de una API externa."""
    return api.get("/user")

class TestMock(unittest.TestCase):
    
    def test_con_mock(self):
        api_mock = Mock()
        api_mock.get.return_value = {"nombre": "Test", "id": 1}
        
        resultado = obtener_usuario(api_mock)
        
        self.assertEqual(resultado["nombre"], "Test")
        api_mock.get.assert_called_once_with("/user")
    
    def test_con_patch(self):
        with patch("builtins.input", return_value="42"):
            valor = input("Ingresa: ")
            self.assertEqual(valor, "42")

# --- Test parametrizado (con subTest) ---
class TestParametrizado(unittest.TestCase):
    
    def test_varios_casos(self):
        casos = [
            (2, 3, 5),
            (0, 0, 0),
            (-1, 1, 0),
            (100, 200, 300),
        ]
        for a, b, esperado in casos:
            with self.subTest(a=a, b=b):
                self.assertEqual(sumar(a, b), esperado)

# ============================
# P Y T E S T   (estilo)
# ============================

# pip install pytest

# Los tests con pytest son funciones, no clases (opcional)
def test_sumar_pytest():
    assert sumar(2, 3) == 5
    assert sumar(10, 20) == 30

def test_dividir_pytest():
    assert dividir(10, 2) == 5
    import pytest
    with pytest.raises(ValueError):
        dividir(10, 0)

# Ejecutar:
# $ python -m unittest 21_unittest.py
# $ pytest 21_unittest.py

# ============================
# T E S T   D E   E J E M P L O
# ============================

# Clase con logica a testear
class Calculadora:
    def __init__(self):
        self.historial = []
    
    def sumar(self, a, b):
        resultado = a + b
        self.historial.append(("suma", a, b, resultado))
        return resultado
    
    def ultimo_resultado(self):
        if not self.historial:
            return None
        return self.historial[-1][-1]

class TestCalculadora(unittest.TestCase):
    
    def setUp(self):
        self.calc = Calculadora()
    
    def test_sumar(self):
        self.assertEqual(self.calc.sumar(3, 5), 8)
    
    def test_historial(self):
        self.calc.sumar(1, 2)
        self.calc.sumar(3, 4)
        self.assertEqual(len(self.calc.historial), 2)
    
    def test_historial_vacio(self):
        self.assertIsNone(self.calc.ultimo_resultado())

if __name__ == "__main__":
    unittest.main(verbosity=2)
