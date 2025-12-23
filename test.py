# test the theatre sqaure
import math

n, m, a = map(int, input().split())

# number of flagstones along each dimension

tiles_n = (n + a - 1) // a
tiles_m = (m + a - 1) // a

# total tiles needed 
total_tiles = (tiles_n * tiles_m)
print(total_tiles)