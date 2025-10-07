import mean_var_std
from unittest import main

# Prueba manual
print("Probando con [0,1,2,3,4,5,6,7,8]:")
print(mean_var_std.calculate([0,1,2,3,4,5,6,7,8]))

print("\n" + "="*50 + "\n")

# Prueba con ValueError
try:
    print("Probando con lista de 8 elementos (debe dar error):")
    print(mean_var_std.calculate([0,1,2,3,4,5,6,7]))
except ValueError as e:
    print(f"Error capturado correctamente: {e}")

print("\n" + "="*50 + "\n")

# Ejecutar pruebas unitarias
print("Ejecutando pruebas unitarias:")
main(module='test_module', exit=False)