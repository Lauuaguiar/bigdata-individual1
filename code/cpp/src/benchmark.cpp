#include "matrix_utils.hpp"
#include <iostream>
#include <fstream>
#include <chrono>
#include <filesystem>

int main(int argc, char** argv) {
    int n = 512, runs = 3;
    if (argc >= 2) n = std::atoi(argv[1]);
    if (argc >= 3) runs = std::atoi(argv[2]);

    auto a = make_matrix(n);
    auto b = make_matrix(n);
    auto c = make_matrix(n);

    std::filesystem::path csv_path = std::filesystem::absolute("../../../data/results_cpp.csv");
    std::ofstream csv(csv_path);
    if (!csv.is_open()) { std::cerr << "Cannot open CSV\n"; return 1; }

    csv << "size,run,time_seconds,gflops\n";

    for (int r = 0; r < runs; r++) {
        zero_matrix(c);

        auto start = std::chrono::high_resolution_clock::now();
        multiply(a, b, c);
        auto end = std::chrono::high_resolution_clock::now();

        double elapsed = std::chrono::duration<double>(end - start).count();
        double gflops = 2.0 * n * n * n / (elapsed * 1e9);

        std::cout << "Run " << r+1 << "/" << runs
                  << ", size=" << n
                  << ", time=" << elapsed << " s"
                  << ", GFLOPS=" << gflops << "\n";

        csv << n << "," << r+1 << "," << elapsed << "," << gflops << "\n";
    }

    std::cout << "Results saved to: " << csv_path << "\n";
}
