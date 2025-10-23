
import random
import time
import csv
import os
import statistics

def make_matrix(n, seed=None):
    """Generate an NxN matrix with random floats."""
    if seed is not None:
        random.seed(seed)
    return [[random.random() for _ in range(n)] for _ in range(n)]

def matmul_naive(A, B):
    """Multiply matrices A and B using triple loop naive approach."""
    n = len(A)
    C = [[0.0]*n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            for j in range(n):
                C[i][j] += A[i][k] * B[k][j]
    return C

def matmul_blocked(A, B, block=32):
    """Multiply matrices A and B using blocked approach."""
    n = len(A)
    C = [[0.0]*n for _ in range(n)]
    for ii in range(0, n, block):
        for jj in range(0, n, block):
            for kk in range(0, n, block):
                for i in range(ii, min(ii+block, n)):
                    for k in range(kk, min(kk+block, n)):
                        for j in range(jj, min(jj+block, n)):
                            C[i][j] += A[i][k]*B[k][j]
    return C

def check_equal(C1, C2, tol=1e-6):
    """Check if two matrices are equal within tolerance."""
    n = len(C1)
    for i in range(n):
        for j in range(n):
            if abs(C1[i][j] - C2[i][j]) > tol:
                return False
    return True

def run_experiment(n, runs, algo="naive", block=32, seed=42, out_csv="results_python.csv"):
    """Run matrix multiplication benchmark for given parameters and save to CSV."""
    A = make_matrix(n, seed=seed)
    B = make_matrix(n, seed=seed+1)
    times = []

    multiply = matmul_naive if algo=="naive" else lambda A,B: matmul_blocked(A,B,block)

    for r in range(runs):
        start = time.perf_counter()
        multiply(A,B)
        end = time.perf_counter()
        times.append(end-start)
        print(f"{algo} Run {r+1}/{runs}, n={n}: {end-start:.6f}s")

    mean_t = statistics.mean(times)
    std_t = statistics.stdev(times) if runs>1 else 0
    gflops = (2*n**3)/(mean_t*1e9)

    os.makedirs(os.path.dirname(out_csv) or ".", exist_ok=True)
    with open(out_csv, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([algo,n,runs,mean_t,std_t,gflops])

    return mean_t, std_t, gflops
