from flask import Flask, request, jsonify, render_template_string
from groq import Groq

app = Flask(__name__)
import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = '''
<!DOCTYPE html>S
<html>
<head><title>My AI Chatbot</title></head>
<body>
<h1>AI Chatbot</h1>
<input id="msg" type="text" placeholder="Type your message...">
<button onclick="send()">Send</button>
<div id="chat"></div>
<script>
function send() {
    var msg = document.getElementById("msg").value;
    fetch("/chat", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({message:msg})})
    .then(r=>r.json()).then(d=>{
        document.getElementById("chat").innerHTML += "<p><b>You:</b> "+msg+"</p><p><b>AI:</b> "+d.reply+"</p>";
        document.getElementById("msg").value = "";
    });
}
</script>
</body>
</html>
'''

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": msg}]
    )
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True)