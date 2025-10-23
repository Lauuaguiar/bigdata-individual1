# test/test_matrix.py
import pytest
from src.matrix_mul import make_matrix, matmul_naive, matmul_blocked, check_equal

def test_small_matrices():
    A = make_matrix(4, seed=0)
    B = make_matrix(4, seed=1)
    C1 = matmul_naive(A, B)
    C2 = matmul_blocked(A, B, block=2)
    assert check_equal(C1, C2)
