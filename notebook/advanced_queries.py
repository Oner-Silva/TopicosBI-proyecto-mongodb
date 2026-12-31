from connect import db

libros = db.libros

print("--- $and implícito ---")
for doc in libros.find({"autor": "Cervantes", "anio": {"$lte": 1615}}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- $or ---")
for doc in libros.find({"$or": [{"autor": "Cervantes"}, {"anio": {"$gte": 1900}}]}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- $not ---")
for doc in libros.find({"anio": {"$not": {"$gte": 2000}}}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- $nor ---")
for doc in libros.find({"$nor": [{"anio": {"$lt": 1500}}, {"stock": 0}]}):
    print(doc.get("titulo"), doc.get("anio"))

print("\n--- Arrays: $all, $size, $elemMatch ---")
print("$all:", list(libros.find({"categorias": {"$all": ["novela", "realismo mágico"]}}, {"titulo": 1})))
print("$size 2:", list(libros.find({"categorias": {"$size": 2}}, {"titulo": 1})))
print(
    "$elemMatch:",
    list(
        libros.find(
            {"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}},
            {"titulo": 1},
        )
    ),
)

print("\n--- Subdocumento y $regex ---")
print("editor.nombre:", list(libros.find({"editorial.nombre": "Sudamericana"}, {"titulo": 1})))
print("regex ^La:", list(libros.find({"titulo": {"$regex": "^La", "$options": "i"}}, {"titulo": 1})))

print("\n--- Orden, skip, limit y count ---")
for doc in libros.find().sort("anio", -1).skip(2).limit(5):
    print(doc.get("titulo"), doc.get("anio"))

print("Cantidad >= 1900:", libros.count_documents({"anio": {"$gte": 1900}}))