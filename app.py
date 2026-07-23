import os
import requests
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    print(request.form)

    prompt = request.form.get("prompt")
    style = request.form.get("style", "Realistic")

    # Convert spaces into URL format
    full_prompt = f"{style} style, {prompt}"
    prompt_url = full_prompt.replace(" ", "%20")
    image_url = f"https://image.pollinations.ai/prompt/{prompt_url}"

    os.makedirs("static/generated", exist_ok=True)

    image_path = "static/generated/output.jpg"

    image = requests.get(image_url)

    print("Status Code:", image.status_code)
    print("Content-Type:", image.headers.get("Content-Type"))

    if image.status_code != 200:
       print("Response:", image.text)
       return f"AI Error:<br><pre>{image.text}</pre>"

    with open(image_path, "wb") as file:
        file.write(image.content)

    return render_template(
    "index.html",
    image=image_path,
    prompt=prompt,
    style=style
 )
if __name__ == "__main__":
    app.run(debug=True)