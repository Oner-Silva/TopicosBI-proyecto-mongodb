from connect import db

libros = db.libros

print("--- 1) Agrupar por autor ---")
pipeline_autor = [
    {"$group": {"_id": "$autor", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
]
for doc in libros.aggregate(pipeline_autor):
    print(doc)

print("\n--- 2) $unwind + $group por categoría ---")
pipeline_cat = [
    {"$unwind": "$categorias"},
    {"$group": {"_id": "$categorias", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
]
for doc in libros.aggregate(pipeline_cat):
    print(doc)

print("\n--- 3) $lookup con editores ---")
pipeline_lookup = [
    {
        "$lookup": {
            "from": "editores",
            "localField": "editor_id",
            "foreignField": "_id",
            "as": "editor_info",
        }
    },
    {"$unwind": {"path": "$editor_info", "preserveNullAndEmptyArrays": True}},
    {"$project": {"titulo": 1, "editor_info.nombre": 1}},
]
for doc in libros.aggregate(pipeline_lookup):
    print(doc)