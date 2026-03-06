from flask import Flask, redirect, request, render_template
import requests

app = Flask(__name__)

CLIENT_ID = "1478810734594101318"
CLIENT_SECRET = "Yd8u2QcZ0wDCRlDmGBBiPOqzYvAt-4O7"
REDIRECT_URI = "SEU_LINK/callback"

@app.route("/")
def home():
    url = f"https://discord.com/oauth2/authorize?client_id={CLIENT_ID}&response_type=code&redirect_uri={REDIRECT_URI}&scope=identify%20guilds.join"
    return redirect(url)

@app.route("/callback")
def callback():
    code = request.args.get("code")

    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI
    }

    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }

    r = requests.post("https://discord.com/api/oauth2/token", data=data, headers=headers)
    token = r.json()["access_token"]

    user = requests.get(
        "https://discord.com/api/users/@me",
        headers={"Authorization": f"Bearer {token}"}
    ).json()

    print(user)

    return render_template("success.html")

app.run(host="0.0.0.0", port=5000)