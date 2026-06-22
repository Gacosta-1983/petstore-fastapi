from fastapi import FastAPI
from models import Pet, Order, User
from database import conn, cursor

app = FastAPI(
    title="PetStore API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"mensaje": "PetStore API funcionando"}

# =========================
# PET
# =========================

@app.post("/pet")
def add_pet(pet: Pet):
    cursor.execute(
        "INSERT INTO pets (id, name, status) VALUES (?, ?, ?)",
        (pet.id, pet.name, pet.status)
    )
    conn.commit()
    return pet

@app.put("/pet")
def update_pet(updated_pet: Pet):
    cursor.execute(
        "UPDATE pets SET name=?, status=? WHERE id=?",
        (updated_pet.name, updated_pet.status, updated_pet.id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        return {"error": "Pet no encontrado"}

    return updated_pet

@app.get("/pet/findByStatus")
def find_by_status(status: str):
    cursor.execute(
        "SELECT id, name, status FROM pets WHERE status=?",
        (status,)
    )
    pets = cursor.fetchall()

    return [
        {"id": pet[0], "name": pet[1], "status": pet[2]}
        for pet in pets
    ]

@app.get("/pet/{pet_id}")
def get_pet(pet_id: int):
    cursor.execute(
        "SELECT id, name, status FROM pets WHERE id=?",
        (pet_id,)
    )
    pet = cursor.fetchone()

    if pet:
        return {"id": pet[0], "name": pet[1], "status": pet[2]}

    return {"error": "Pet no encontrado"}

@app.delete("/pet/{pet_id}")
def delete_pet(pet_id: int):
    cursor.execute(
        "DELETE FROM pets WHERE id=?",
        (pet_id,)
    )
    conn.commit()

    if cursor.rowcount == 0:
        return {"error": "Pet no encontrado"}

    return {"mensaje": "Pet eliminado"}

@app.get("/pets/count")
def count_pets():
    cursor.execute("SELECT COUNT(*) FROM pets")
    total = cursor.fetchone()[0]
    return {"total_mascotas": total}

# =========================
# STORE
# =========================

@app.get("/store/inventory")
def get_inventory():
    cursor.execute("""
                   SELECT status, COUNT(*)
                   FROM pets
                   GROUP BY status
                   """)
    inventory = cursor.fetchall()

    return {
        status: cantidad
        for status, cantidad in inventory
    }

@app.post("/store/order")
def create_order(order: Order):
    cursor.execute(
        "INSERT INTO orders (id, petId, quantity, status, complete) VALUES (?, ?, ?, ?, ?)",
        (order.id, order.petId, order.quantity, order.status, order.complete)
    )
    conn.commit()
    return order

@app.get("/store/order/{order_id}")
def get_order(order_id: int):
    cursor.execute(
        "SELECT id, petId, quantity, status, complete FROM orders WHERE id=?",
        (order_id,)
    )
    order = cursor.fetchone()

    if order:
        return {
            "id": order[0],
            "petId": order[1],
            "quantity": order[2],
            "status": order[3],
            "complete": bool(order[4])
        }

    return {"error": "Order no encontrado"}

@app.delete("/store/order/{order_id}")
def delete_order(order_id: int):
    cursor.execute(
        "DELETE FROM orders WHERE id=?",
        (order_id,)
    )
    conn.commit()

    if cursor.rowcount == 0:
        return {"error": "Order no encontrado"}

    return {"mensaje": "Order eliminado"}

# =========================
# USER
# =========================

@app.post("/user")
def create_user(user: User):
    cursor.execute(
        """
        INSERT INTO users (id, username, firstName, lastName, email, password, phone, userStatus)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user.id,
            user.username,
            user.firstName,
            user.lastName,
            user.email,
            user.password,
            user.phone,
            user.userStatus
        )
    )
    conn.commit()
    return user

@app.get("/user/login")
def login_user(username: str, password: str):
    cursor.execute(
        "SELECT username FROM users WHERE username=? AND password=?",
        (username, password)
    )
    user = cursor.fetchone()

    if user:
        return {"mensaje": "Login exitoso", "username": username}

    return {"error": "Usuario o contraseña incorrectos"}

@app.get("/user/logout")
def logout_user():
    return {"mensaje": "Logout exitoso"}

@app.get("/user/{username}")
def get_user(username: str):
    cursor.execute(
        """
        SELECT id, username, firstName, lastName, email, password, phone, userStatus
        FROM users
        WHERE username=?
        """,
        (username,)
    )
    user = cursor.fetchone()

    if user:
        return {
            "id": user[0],
            "username": user[1],
            "firstName": user[2],
            "lastName": user[3],
            "email": user[4],
            "password": user[5],
            "phone": user[6],
            "userStatus": user[7]
        }

    return {"error": "User no encontrado"}