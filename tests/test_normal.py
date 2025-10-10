"""
Test des opérations mathématiques avec des valeurs normales
Tests correspondant aux lignes T1, T4, T7, T10, T14 de la matrice de test
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pytest
else:
    try:
        import pytest  # type: ignore
    except Exception:
        # Minimal fallback providing pytest.approx behaviour used in this test file.
        import math
        class _Approx:
            def __init__(self, expected, rel=1e-12, abs_tol=1e-12):
                self.expected = expected
                self.rel = rel
                self.abs_tol = abs_tol
            def __eq__(self, other):
                try:
                    return math.isclose(other, self.expected, rel_tol=self.rel, abs_tol=self.abs_tol)
                except Exception:
                    return False
        def _approx(expected, rel=1e-12, abs_tol=1e-12):
            return _Approx(expected, rel=rel, abs_tol=abs_tol)
        class _DummyPytestModule:
            approx = staticmethod(_approx)
        pytest = _DummyPytestModule()

import mathematique

class TestOperationsNormales:
    """Test des opérations avec des valeurs normales"""
    
    def test_addition_normale(self):
        """Test T1: addition(3, 2) = 5"""
        result = mathematique.addition(3, 2)
        assert result == 5
        
    def test_soustraction_normale(self):
        """Test T4: soustraction(3, 2) = 1"""
        result = mathematique.soustraction(3, 2)
        assert result == 1
        
    def test_multiplication_normale(self):
        """Test T7: multiplication(3, 2) = 6"""
        result = mathematique.multiplication(3, 2)
        assert result == 6
        
    def test_division_normale(self):
        """Test T10: division(6, 2) = 3"""
        result = mathematique.division(6, 2)
        assert result == 3.0
        
    def test_puissance_normale(self):
        """Test T14: puissance(2, 3) = 8"""
        result = mathematique.puissance(2, 3)
        assert result == 8
        
    def test_operations_nombres_negatifs(self):
        """Tests avec des nombres négatifs"""
        # Test T2: addition(-1, 1) = 0
        assert mathematique.addition(-1, 1) == 0
        
        # Test T8: multiplication(-1, 5) = -5
        assert mathematique.multiplication(-1, 5) == -5
        
        # Test T11: division(-10, 2) = -5
        assert mathematique.division(-10, 2) == -5.0
        
    def test_operations_nombres_decimaux(self):
        """Tests avec des nombres décimaux"""
        assert mathematique.addition(2.5, 1.5) == 4.0
        assert mathematique.soustraction(5.7, 2.2) == pytest.approx(3.5)
        assert mathematique.multiplication(1.5, 2.0) == 3.0
        assert mathematique.division(7.5, 2.5) == 3.0