from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "GitHub User Info API Running"

@app.route("/user/<username>")
def github_user(username):
    url = f"https://api.github.com/users/{username}"

    r = requests.get(url)

    if r.status_code != 200:
        return jsonify({"error": "User not found"}), 404

    data = r.json()

    return jsonify({
        "name": data.get("name"),
        "username": data.get("login"),
        "bio": data.get("bio"),
        "followers": data.get("followers"),
        "following": data.get("following"),
        "public_repos": data.get("public_repos"),
        "avatar": data.get("avatar_url"),
        "profile": data.get("html_url"),
        "location": data.get("location")
    })

if __name__ == "__main__":
    app.run()
