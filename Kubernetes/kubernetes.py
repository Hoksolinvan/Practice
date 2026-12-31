import random
import socket
from flask import Flask 
 

app = Flask(__name__)


JOKES = [
    "What has an eye, but cannot see? A needle.",
    "What has a head and a tail, but no body? A coin.",
    "What has keys but can't open locks? A piano.",
    "Why did the scarecrow win an award? Because he was outstanding in his field.",
] 



@app.route("/")
def tell_a_joke():
    joke = random.choice(JOKES)
    hostname = socket.gethostname()
    return f"<h1>Here's a joke for you:</h1><p>{joke}</p><p>Served from: {hostname}</p>"


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)

