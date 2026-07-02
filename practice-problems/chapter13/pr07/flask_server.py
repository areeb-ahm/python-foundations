from flask import Flask

# Initialize the Flask application
app = Flask(__name__)

# Define the root route (homepage)
@app.route("/")
def home():
    return "<h1>Hello from my Ubuntu Flask Server!</h1>"

# Define an additional route with dynamic data
@app.route("/user/<name>")
def greet_user(name):
    return f"Welcome back, {name}!"

# Run the server locally
if __name__ == "__main__":
    app.run(debug=True)
