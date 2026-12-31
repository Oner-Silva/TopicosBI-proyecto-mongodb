from bson.objectid import ObjectId
from connect import db

libros = db.libros

print("--- Todos los libros ---")
for doc in libros.find():
    print(doc)

print("\n--- Por autor ---")
for doc in libros.find({"autor": "Gabriel García Márquez"}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- Año >= 1950 ---")
for doc in libros.find({"anio": {"$gte": 1950}}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- Buscar por ObjectId ---")
muestra = libros.find_one()
if muestra:
    encontrado = libros.find_one({"_id": ObjectId(muestra["_id"])})
    print(encontrado.get("titulo") if encontrado else None)