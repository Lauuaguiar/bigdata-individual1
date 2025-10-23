#pragma once
#include <vector>
#include <cstdlib>

std::vector<std::vector<double>> make_matrix(int n);
void multiply(const std::vector<std::vector<double>>& a,
              const std::vector<std::vector<double>>& b,
              std::vector<std::vector<double>>& c);
void zero_matrix(std::vector<std::vector<double>>& m);
