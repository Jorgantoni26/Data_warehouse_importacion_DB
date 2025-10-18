import ftfy

input_file = r"C:\Users\LENOVO\Downloads\covid19\Covid19Casos.csv"
output_file = r"C:\Users\LENOVO\Downloads\covid19\Covid19Casos_UTF8_test_100k.csv"

# Reemplazo de vocales con tilde por letras simples, ñ -> n, ü -> u
replacements = {
    'á':'a','é':'e','í':'i','ó':'o','ú':'u',
    'Á':'A','É':'E','Í':'I','Ó':'O','Ú':'U',
    'ñ':'n','Ñ':'N',
    'ü':'u','Ü':'U'
}

with open(input_file, 'r', encoding='latin1', errors='ignore') as infile, \
     open(output_file, 'w', encoding='utf-8') as outfile:

    # Cabecera
    header = infile.readline()
    outfile.write(header)

    for i, line in enumerate(infile, start=1):
        if i > 100000:  # solo los primeros 100k registros
            break
        # Arregla mojibake / tildes mal codificadas
        line_fixed = ftfy.fix_text(line)
        # Reemplaza tildes, ñ y ü -> letras simples
        for bad, good in replacements.items():
            line_fixed = line_fixed.replace(bad, good)
        outfile.write(line_fixed)

print(" Archivo de prueba con 100.000 registros listo, tildes, ñ y ü reemplazadas")
