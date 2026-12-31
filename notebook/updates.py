from pymongo import UpdateOne
from connect import db

libros = db.libros

# update_one: aumentar stock en 1 si existe el campo
res = libros.update_one({"titulo": "Don Quijote"}, {"$inc": {"stock": 1}})
print("update_one:", res.matched_count, res.modified_count)

# update_many: agregar campo disponible
res2 = libros.update_many({}, {"$set": {"disponible": True}})
print("update_many:", res2.matched_count, res2.modified_count)

# replace_one: reemplazar un documento de prueba (evita pisar el original si ya está cargado)
nuevo = {
    "titulo": "Don Quijote — edición nueva",
    "autor": "Cervantes",
    "anio": 1605,
    "categorias": ["clásico"],
    "stock": 2,
    "disponible": True,
}
res3 = libros.replace_one({"titulo": "Don Quijote — edición nueva"}, nuevo, upsert=False)
print("replace_one:", res3.matched_count, res3.modified_count)

# bulk_write: ejemplo seguro sobre un título de prueba
operaciones = [
    UpdateOne({"titulo": "Libro Prueba Bulk"}, {"$set": {"stock": 5}}, upsert=False),
]
res_bulk = libros.bulk_write(operaciones)
print("bulk_write modified:", res_bulk.modified_count)