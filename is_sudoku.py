# Define a procedure, check_sudoku,
# that takes as input a square list
# of lists representing an n x n
# sudoku puzzle solution and returns the boolean
# True if the input is a valid
# sudoku square and returns the boolean False
# otherwise.

# A valid sudoku square satisfies these
# two properties:

#   1. Each column of the square contains
#       each of the whole numbers from 1 to n exactly once.

#   2. Each row of the square contains each
#       of the whole numbers from 1 to n exactly once.

# You may assume the the input is square and contains at
# least one row and column.


from src.check_sudoku import check_sudoku
import casos_test.casos_test_sudoku as casosTest


if __name__ == "__main__":

    import casos_test.casos_test_sudoku as casosTest

    assert check_sudoku(casosTest.correcto) is True
    assert check_sudoku(casosTest.incorrecto_repeticion_fila) is False
    assert check_sudoku(casosTest.incorrecto_repeticion_columna) is False
    assert check_sudoku(casosTest.incorrecto_rango) is False
    assert check_sudoku(casosTest.incorrecto__no_enteros) is False
    assert check_sudoku(casosTest.incorrecto_flotantes) is False
    assert check_sudoku(casosTest.incorrecto_longitud) is False



    
