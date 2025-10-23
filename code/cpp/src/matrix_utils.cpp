#include "matrix_utils.hpp"
#include <cstdlib>

std::vector<std::vector<double>> make_matrix(int n) {
    std::vector<std::vector<double>> m(n, std::vector<double>(n));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            m[i][j] = static_cast<double>(rand()) / RAND_MAX;
    return m;
}

void zero_matrix(std::vector<std::vector<double>>& m) {
    for (auto& row : m)
        for (auto& val : row)
            val = 0.0;
}

void multiply(const std::vector<std::vector<double>>& a,
              const std::vector<std::vector<double>>& b,
              std::vector<std::vector<double>>& c) {
    int n = a.size();
    for (int i = 0; i < n; i++)
        for (int k = 0; k < n; k++)
            for (int j = 0; j < n; j++)
                c[i][j] += a[i][k] * b[k][j];
}
