
set_a = {1, 2, 3, 4, 5, 6}
set_b = {4, 5, 6, 7, 8, 9}

print("Set A:", set_a)
print("Set B:", set_b)

gabungan = set_a | set_b
print("\nGabungan (Union):", gabungan)

irisan = set_a & set_b
print("Irisan (Intersection):", irisan)

selisih_a_b = set_a - set_b
print("Selisih A - B:", selisih_a_b)

selisih_b_a = set_b - set_a
print("Selisih B - A:", selisih_b_a)