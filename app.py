from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)  # дозволяє звернення з frontend

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="base1",
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

# connection = pymysql.connect(
#     host="localhost",
#     user="root",
#     password="",
#     database="base1",
#     cursorclass=pymysql.cursors.DictCursor
# )

# ===== GET apples =====
# @app.route("/api/apples", methods=["GET"])
# def get_apples():
#     with connection.cursor() as cursor:
#         cursor.execute("SELECT name, price FROM apples")
#         return jsonify(cursor.fetchall())

# @app.route("/api/apples", methods=["GET"])
# def get_apples():
#     connection = get_connection()
#     with connection.cursor() as cursor:
#         cursor.execute("SELECT name, price FROM apples")
#         data = cursor.fetchall()
#     connection.close()
#     return jsonify(data)


@app.route("/api/apples", methods=["GET"])
def get_apples():
    conn = get_connection()
    with conn.cursor() as c:
        c.execute("SELECT id, name, price FROM apples")
        data = c.fetchall()
    conn.close()
    return jsonify(data)

# ===== POST apples =====
# @app.route("/api/apples", methods=["POST"])
# def add_apple():
#     data = request.json
#     with connection.cursor() as cursor:
#         cursor.execute(
#             "INSERT INTO apples (name, price) VALUES (%s, %s)",
#             (data["name"], data["price"])
#         )
#         connection.commit()
#     return jsonify({"status": "apple added"})

@app.route("/api/apples", methods=["POST"])
def add_apple():
    data = request.get_json()

    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO apples (name, price) VALUES (%s, %s)",
            (data["name"], data["price"])
        )
    connection.close()

    return jsonify({"status": "ok"})

# # ===== PUT apples ====
#
# @app.route("/api/apples/<int:apple_id>", methods=["PUT"])
# def update_apple(apple_id):
#     data = request.get_json()
#
#     connection = get_connection()
#     with connection.cursor() as cursor:
#         cursor.execute(
#             "UPDATE apples SET name=%s, price=%s WHERE id=%s",
#             (data["name"], data["price"], apple_id)
#         )
#     connection.close()
#
#     return jsonify({"status": "apple updated"})
#
# # ===== DELETE apples ====
#
# @app.route("/api/apples/<int:apple_id>", methods=["DELETE"])
# def delete_apple(apple_id):
#     connection = get_connection()
#     with connection.cursor() as cursor:
#         cursor.execute(
#             "DELETE FROM apples WHERE id=%s",
#             (apple_id,)
#         )
#     connection.close()
#
#     return jsonify({"status": "apple deleted"})

@app.route("/api/apples/<int:id>", methods=["PUT"])
def update_apple(id):
    data = request.json
    conn = get_connection()
    with conn.cursor() as c:
        c.execute(
            "UPDATE apples SET name=%s, price=%s WHERE id=%s",
            (data["name"], data["price"], id)
        )
    conn.close()
    return jsonify({"status": "updated"})


@app.route("/api/apples/<int:id>", methods=["DELETE"])
def delete_apple(id):
    conn = get_connection()
    with conn.cursor() as c:
        c.execute("DELETE FROM apples WHERE id=%s", (id,))
    conn.close()
    return jsonify({"status": "deleted"})


# ===== GET pears =====
@app.route("/api/pears", methods=["GET"])
def get_pears():
    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute("SELECT name, price FROM pears")
        data = cursor.fetchall()
    connection.close()
    return jsonify(data)


# ===== POST pears =====
@app.route("/api/pears", methods=["POST"])
def add_pear():
    data = request.get_json()

    connection = get_connection()
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO pears (name, price) VALUES (%s, %s)",
            (data["name"], data["price"])
        )
    connection.close()

    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)
