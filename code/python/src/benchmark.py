import numpy as np
import time
import csv
import os
import sys

# Tamaño y número de ejecuciones
n = int(sys.argv[1]) if len(sys.argv) > 1 else 512
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 3

# Carpeta data en la raíz del proyecto (ruta absoluta)
data_dir = r"C:\Users\laura\OneDrive\Escritorio\BigData\Individual1\data"
os.makedirs(data_dir, exist_ok=True)
csv_file = os.path.join(data_dir, "results_python.csv")

# Generar matrices aleatorias
a = np.random.rand(n, n)
b = np.random.rand(n, n)

# Abrir CSV y hacer benchmark
with open(csv_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["run", "size", "time", "GFLOPS", "version"])
    
    for r in range(1, runs+1):
        start = time.time()
        c = a @ b
        elapsed = time.time() - start
        gflops = 2 * n**3 / (elapsed * 1e9)
        print(f"Run {r}/{runs}, size={n}, time={elapsed:.5f} s, GFLOPS={gflops:.6f}")
        writer.writerow([r, n, elapsed, gflops, "python"])

print(f"Results saved to: {csv_file}")
