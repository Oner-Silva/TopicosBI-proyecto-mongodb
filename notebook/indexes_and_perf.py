from connect import db

libros = db.libros

# Simple
libros.create_index("titulo")

# Compuesto
libros.create_index([("autor", 1), ("anio", -1)])

# Multikey (array)
libros.create_index("categorias")

# Único y disperso (sparse)
libros.create_index("isbn", unique=True, sparse=True)

print("Índices actuales:", libros.index_information())

# Ejemplo de eliminación y recreación para no dejarlo borrado
libros.drop_index("titulo_1")
print("Tras drop_index titulo_1:", list(libros.index_information().keys()))
libros.create_index("titulo")