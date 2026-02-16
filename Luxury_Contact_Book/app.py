from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)
DATA_FILE = "contacts.json"

# Load contacts
def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

# Save contacts
def save_contacts(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# Home Page
@app.route("/")
def index():
    contacts = load_contacts()
    return render_template("index.html", contacts=contacts)

# Add Contact
@app.route("/add", methods=["GET", "POST"])
def add_contact():
    if request.method == "POST":
        contacts = load_contacts()

        new_contact = {
            "name": request.form["name"],
            "phone": request.form["phone"],
            "email": request.form["email"],
            "address": request.form["address"]
        }

        contacts.append(new_contact)
        save_contacts(contacts)
        return redirect("/")

    return render_template("add.html")

# Delete Contact
@app.route("/delete/<phone>")
def delete_contact(phone):
    contacts = load_contacts()
    contacts = [c for c in contacts if c["phone"] != phone]
    save_contacts(contacts)
    return redirect("/")

# Search Contact
@app.route("/search", methods=["POST"])
def search_contact():
    query = request.form["query"].lower()
    contacts = load_contacts()

    filtered = [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"]
    ]

    return render_template("index.html", contacts=filtered)

# Update Contact
@app.route("/update/<phone>", methods=["GET", "POST"])
def update_contact(phone):
    contacts = load_contacts()
    contact = next((c for c in contacts if c["phone"] == phone), None)

    if request.method == "POST":
        contact["name"] = request.form["name"]
        contact["phone"] = request.form["phone"]
        contact["email"] = request.form["email"]
        contact["address"] = request.form["address"]

        save_contacts(contacts)
        return redirect("/")

    return render_template("update.html", contact=contact)

if __name__ == "__main__":
    app.run(debug=True)
