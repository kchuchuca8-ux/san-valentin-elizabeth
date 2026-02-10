from flask import Flask, render_template_string, send_from_directory

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Para Elizabeth 💖</title>

<style>
body {
    margin: 0;
    height: 100vh;
    background: linear-gradient(135deg, #ff758c, #ff7eb3);
    font-family: Arial, sans-serif;
    display: flex;
    justify-content: center;
    align-items: center;
    overflow: hidden;
    color: white;
}

.container {
    text-align: center;
    background: rgba(255,255,255,0.18);
    padding: 35px;
    border-radius: 22px;
    box-shadow: 0 0 30px rgba(0,0,0,0.35);
    width: 90%;
    max-width: 420px;
}

h1 {
    font-size: 2.3em;
}

button {
    background: #ff4d6d;
    border: none;
    color: white;
    padding: 12px 24px;
    margin: 10px;
    font-size: 16px;
    border-radius: 16px;
    cursor: pointer;
}

button:hover {
    background: #ff1e4d;
}

#mensaje {
    font-size: 1.25em;
    margin-top: 20px;
    line-height: 1.4em;
}

#foto {
    display: none;
    margin-top: 20px;
    width: 100%;
    border-radius: 18px;
    box-shadow: 0 0 20px rgba(0,0,0,0.45);
    animation: aparecer 1.5s ease forwards;
}

@keyframes aparecer {
    from { opacity: 0; transform: scale(0.8); }
    to { opacity: 1; transform: scale(1); }
}

#no {
    position: relative;
}

.corazon {
    position: fixed;
    bottom: -20px;
    width: 20px;
    height: 20px;
    background: red;
    transform: rotate(45deg);
    animation: subir 4s linear forwards;
}

.corazon::before,
.corazon::after {
    content: "";
    width: 20px;
    height: 20px;
    background: red;
    border-radius: 50%;
    position: absolute;
}

.corazon::before {
    top: -10px;
}

.corazon::after {
    left: -10px;
}

@keyframes subir {
    to {
        transform: translateY(-110vh) rotate(45deg);
        opacity: 0;
    }
}
</style>
</head>

<body>

<div class="container">
    <h1>💖 Hola Elizabeth 💖</h1>
    <p>Este detalle lo hice pensando solo en ti…</p>

    <div id="mensaje">
        ¿Quieres ser mi San Valentín? ❤️🌹
    </div>

    <img id="foto" src="/foto">

    <div>
        <button onclick="decirSi()">💖 Sí</button>
        <button id="no" onmouseover="moverNo()">💔 No</button>
    </div>
</div>

<audio id="musica">
    <source src="/musica" type="audio/mpeg">
</audio>

<script>
function decirSi() {
    const musica = document.getElementById("musica");
    musica.volume = 0.6;
    musica.play();

    document.getElementById("mensaje").innerHTML =
        "💘 Elizabeth 💘<br><br>" +
        "Desde que llegaste, mis días tienen más luz,<br>" +
        "más sonrisas y más razones para creer en el amor.<br><br>" +
        "Gracias por ser tú,<br>" +
        "por tu ternura y tu forma de iluminar todo ✨<br><br>" +
        "¿Seguimos escribiendo esta historia juntos? ❤️";

    document.getElementById("foto").style.display = "block";
    crearCorazones();
}

function moverNo() {
    const noBtn = document.getElementById("no");
    const x = Math.random() * 250 - 125;
    const y = Math.random() * 250 - 125;
    noBtn.style.transform = `translate(${x}px, ${y}px)`;
}

function crearCorazones() {
    for (let i = 0; i < 35; i++) {
        const c = document.createElement("div");
        c.className = "corazon";
        c.style.left = Math.random() * 100 + "vw";
        c.style.animationDuration = (2 + Math.random() * 3) + "s";
        document.body.appendChild(c);
        setTimeout(() => c.remove(), 5000);
    }
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/musica")
def musica():
    return send_from_directory(".", "musica.mp3")

@app.route("/foto")
def foto():
    return send_from_directory(".", "foto.jpg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
