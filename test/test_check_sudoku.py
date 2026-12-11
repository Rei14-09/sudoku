import pytest
from src.check_sudoku import check_sudoku
import casos_test.casos_test_sudoku as casos_test

@pytest.mark.sudoku_valido
@pytest.mark.parametrize("sudoku,expected",
                        [ 
                        (casos_test.correcto, True),
                        (casos_test.incorrecto_repeticion_fila, False),
                        (casos_test.incorrecto_repeticion_columna, False),
                        (casos_test.incorrecto_rango, False),
                        (casos_test.incorrecto__no_enteros, False),
                        (casos_test.incorrecto_flotantes, False),
                        (casos_test.incorrecto_longitud, False) ])

def test_check_sudoku(sudoku, expected):
    assert check_sudoku(sudoku) == expected