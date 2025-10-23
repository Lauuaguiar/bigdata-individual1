cmake_minimum_required(VERSION 3.10)
project(matrix_benchmark)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(matrix_benchmark
    src/benchmark.cpp
    src/matrix_utils.cpp
)
