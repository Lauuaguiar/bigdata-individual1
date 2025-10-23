package org.example;

import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.util.Random;

public class MatrixBenchmark {

    public static void main(String[] args) {
        int n = args.length > 0 ? Integer.parseInt(args[0]) : 512;
        int runs = args.length > 1 ? Integer.parseInt(args[1]) : 3;

        String dataDir = "C:\\Users\\laura\\OneDrive\\Escritorio\\BigData\\Individual1\\data";
        new File(dataDir).mkdirs();
        String csvFile = dataDir + "\\results_java.csv";

        Random rand = new Random();

        double[][] a = new double[n][n];
        double[][] b = new double[n][n];
        double[][] c = new double[n][n];

        // Inicializar matrices aleatorias
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                a[i][j] = rand.nextDouble();
                b[i][j] = rand.nextDouble();
            }
        }

        try (FileWriter writer = new FileWriter(csvFile)) {
            writer.write("run,size,time,GFLOPS,version\n");

            for (int r = 1; r <= runs; r++) {

                for (int i = 0; i < n; i++)
                    for (int j = 0; j < n; j++)
                        c[i][j] = 0;

                long start = System.nanoTime();

                for (int i = 0; i < n; i++) {
                    for (int j = 0; j < n; j++) {
                        for (int k = 0; k < n; k++) {
                            c[i][j] += a[i][k] * b[k][j];
                        }
                    }
                }

                double elapsed = (System.nanoTime() - start) / 1e9;
                double gflops = 2.0 * n * n * n / (elapsed * 1e9);

                System.out.printf("Run %d/%d, size=%d, time=%.5f s, GFLOPS=%.6f%n", r, runs, n, elapsed, gflops);
                writer.write(String.format("%d,%d,%.5f,%.6f,java\n", r, n, elapsed, gflops));
            }

            System.out.println("Results saved to: " + csvFile);

        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
