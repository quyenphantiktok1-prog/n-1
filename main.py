from flask import Flask, render_template_string, request, redirect
import json
import os

app = Flask(__name__)

DATA_FILE = "views.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({}, f)


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


@app.route("/", methods=["GET", "POST"])
def index():
    data = load_data()

    # Thêm view
    if request.method == "POST":
        if "username" in request.form:
            username = request.form["username"]
            if username in data:
                data[username] += 1
            else:
                data[username] = 1
            save_data(data)

        # Reset toàn bộ
        if "reset" in request.form:
            data = {}
            save_data(data)

        return redirect("/")

    total_views = sum(data.values())
    top_users = sorted(data.items(), key=lambda x: x[1], reverse=True)[:5]

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Admin View Panel</title>
        <link 
href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" 
rel="stylesheet">
    </head>
    <body class="bg-dark text-light">

    <div class="container mt-5">
        <h1 class="text-center mb-4">🚀 Admin View Panel</h1>

        <div class="card p-4 bg-secondary">
            <form method="POST">
                <div class="input-group">
                    <input name="username" class="form-control" 
placeholder="Enter username">
                    <button class="btn btn-warning">Add View</button>
                </div>
            </form>
        </div>

        <div class="mt-3">
            <form method="POST">
                <button name="reset" value="1" class="btn btn-danger">
                    🔄 Reset All Data
                </button>
            </form>
        </div>

        <div class="row mt-4">
            <div class="col-md-6">
                <div class="card bg-success p-3">
                    <h4>Total Views</h4>
                    <h2>{{ total_views }}</h2>
                </div>
            </div>

            <div class="col-md-6">
                <div class="card bg-info p-3">
                    <h4>Total Users</h4>
                    <h2>{{ data|length }}</h2>
                </div>
            </div>
        </div>

        <div class="card mt-4 p-3 bg-secondary">
            <h4>📊 All Users</h4>
            <table class="table table-dark table-striped">
                <thead>
                    <tr>
                        <th>Username</th>
                        <th>Views</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for user, views in data.items() %}
                    <tr>
                        <td>{{ user }}</td>
                        <td>{{ views }}</td>
                        <td>
                            <a href="/delete/{{ user }}" class="btn btn-sm 
btn-danger">
                                Delete
                            </a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>

        <div class="card mt-4 p-3 bg-secondary">
            <h4>🏆 Top 5 Users</h4>
            <ul class="list-group">
                {% for user, views in top_users %}
                <li class="list-group-item d-flex justify-content-between 
align-items-center">
                    {{ user }}
                    <span class="badge bg-danger">{{ views }}</span>
                </li>
                {% endfor %}
            </ul>
        </div>

    </div>

    </body>
    </html>
    """

    return render_template_string(html, data=data, 
total_views=total_views, top_users=top_users)


@app.route("/delete/<username>")
def delete_user(username):
    data = load_data()
    if username in data:
        del data[username]
        save_data(data)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

