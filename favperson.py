from flask import Flask, render_template_string

app = Flask(__name__)

# --- CUSTOMIZE YOUR MESSAGE HERE ---
FAVOURITE_PERSON_NAME = "My Dearest"  # Replace with their name!
YOUR_NAME = "Me"                      # Replace with your name!

SURPRISE_MESSAGES = [
    "You are the brightest part of my 2026, and I can't wait to make even more memories with you in 2027!",
    "Thank you for always being my safe space, my biggest smile, and my favorite person. Happy New Year!",
    "May 2027 bring you endless laughter, success, peace, and everything your heart desires. I'm always cheering for you!",
    "No matter what 2027 holds, as long as you're in it, it's going to be an amazing year. Cheers to us!"
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>A 2027 Surprise For {{ person_name }}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: radial-gradient(circle at center, #1e1b4b 0%, #090d16 100%);
            color: #ffffff;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            overflow: hidden;
            text-align: center;
        }
        canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }
        .container {
            position: relative;
            z-index: 2;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px;
            width: 100%;
            max-width: 500px;
        }
        h1 {
            font-size: clamp(1.8rem, 5vw, 2.5rem);
            color: #ffd700;
            text-shadow: 0 0 15px rgba(255, 215, 0, 0.5);
            margin-bottom: 10px;
        }
        .subtitle {
            font-size: 1rem;
            color: #cbd5e1;
            margin-bottom: 40px;
        }

        /* --- 3D Gift Box Styling --- */
        .box-wrapper {
            position: relative;
            width: 160px;
            height: 140px;
            cursor: pointer;
            margin-bottom: 30px;
            transition: transform 0.3s ease;
        }
        .box-wrapper:hover {
            transform: scale(1.06);
        }
        .box-wrapper.shaking {
            animation: shake 0.5s infinite;
        }
        @keyframes shake {
            0%, 100% { transform: rotate(0deg); }
            25% { transform: rotate(-4deg); }
            75% { transform: rotate(4deg); }
        }
        .box-body {
            position: absolute;
            bottom: 0;
            width: 160px;
            height: 110px;
            background: linear-gradient(135deg, #be123c, #e11d48);
            border-radius: 0 0 10px 10px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.6), 0 0 25px rgba(255, 215, 0, 0.25);
        }
        .box-body::before {
            content: '';
            position: absolute;
            left: 50%;
            transform: translateX(-50%);
            width: 26px;
            height: 100%;
            background: linear-gradient(90deg, #f59e0b, #fde047, #f59e0b);
        }
        .box-lid {
            position: absolute;
            top: 0;
            left: -10px;
            width: 180px;
            height: 40px;
            background: linear-gradient(135deg, #e11d48, #fb7185);
            border-radius: 8px;
            z-index: 3;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.4);
            transition: transform 0.7s cubic-bezier(0.175, 0.885, 0.32, 1.275), opacity 0.6s ease;
        }
        .box-lid::before {
            content: '';
            position: absolute;
            left: 50%;
            transform: translateX(-50%);
            width: 26px;
            height: 100%;
            background: linear-gradient(90deg, #f59e0b, #fde047, #f59e0b);
        }
        .bow {
            position: absolute;
            top: -22px;
            left: 50%;
            transform: translateX(-50%);
            width: 60px;
            height: 25px;
            display: flex;
            justify-content: space-between;
        }
        .bow::before, .bow::after {
            content: '';
            width: 28px;
            height: 24px;
            border: 5px solid #fde047;
            border-radius: 50% 50% 0 50%;
            transform: rotate(-15deg);
        }
        .bow::after {
            border-radius: 50% 50% 50% 0;
            transform: rotate(15deg);
        }

        /* Opened State */
        .box-wrapper.open .box-lid {
            transform: translateY(-90px) rotate(-25deg);
            opacity: 0;
        }

        /* --- Wish Card --- */
        .wish-card {
            display: none;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 215, 0, 0.4);
            border-radius: 16px;
            padding: 25px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
            animation: popIn 0.6s ease forwards;
            margin-top: 10px;
        }
        @keyframes popIn {
            from { opacity: 0; transform: scale(0.8) translateY(20px); }
            to { opacity: 1; transform: scale(1) translateY(0); }
        }
        .wish-card h2 {
            color: #fde047;
            font-size: 1.4rem;
            margin-bottom: 12px;
        }
        .wish-card p {
            color: #f1f5f9;
            font-size: 1.1rem;
            line-height: 1.6;
            margin-bottom: 15px;
        }
        .sender {
            font-style: italic;
            color: #38bdf8;
            font-size: 0.95rem;
        }
        .btn {
            margin-top: 20px;
            padding: 10px 22px;
            background: linear-gradient(90deg, #f59e0b, #fbbf24);
            color: #0f172a;
            font-weight: bold;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 0.95rem;
            transition: transform 0.2s;
            display: none;
        }
        .btn:hover {
            transform: scale(1.05);
        }
    </style>
</head>
<body>
    <canvas id="fireworks"></canvas>

    <div class="container">
        <h1>Happy New Year 2027!</h1>
        <p class="subtitle" id="instruction">Hey {{ person_name }}, tap the gift box to open your surprise!</p>

        <div class="box-wrapper shaking" id="giftBox" onclick="openBox()">
            <div class="box-lid">
                <div class="bow"></div>
            </div>
            <div class="box-body"></div>
        </div>

        <div class="wish-card" id="wishCard">
            <h2>✨ For {{ person_name }} ✨</h2>
            <p id="wishText"></p>
            <div class="sender">— With love, {{ sender_name }}</div>
        </div>

        <button class="btn" id="nextBtn" onclick="showNextWish()">Open Another Wish 🎁</button>
    </div>

    <script>
        const wishes = {{ wishes | tojson }};
        let currentIndex = 0;
        let isOpen = false;

        function openBox() {
            const box = document.getElementById("giftBox");
            const card = document.getElementById("wishCard");
            const btn = document.getElementById("nextBtn");
            const instruction = document.getElementById("instruction");

            if (!isOpen) {
                box.classList.remove("shaking");
                box.classList.add("open");
                instruction.innerText = "Wishing you the most magical 2027!";
                isOpen = true;

                // Show first wish
                document.getElementById("wishText").innerText = wishes[currentIndex];
                card.style.display = "block";
                btn.style.display = "inline-block";

                // Burst of fireworks
                for (let i = 0; i < 6; i++) {
                    setTimeout(() => {
                        createFirework(
                            Math.random() * canvas.width,
                            Math.random() * (canvas.height * 0.5)
                        );
                    }, i * 250);
                }
            }
        }

        function showNextWish() {
            currentIndex = (currentIndex + 1) % wishes.length;
            const wishText = document.getElementById("wishText");
            const card = document.getElementById("wishCard");

            wishText.innerText = wishes[currentIndex];
            // Re-trigger pop animation
            card.style.animation = 'none';
            card.offsetHeight; // trigger reflow
            card.style.animation = 'popIn 0.5s ease forwards';

            createFirework(canvas.width / 2, canvas.height * 0.35);
        }

        // --- Fireworks Canvas ---
        const canvas = document.getElementById("fireworks");
        const ctx = canvas.getContext("2d");
        let particles = [];

        function resize() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        window.addEventListener("resize", resize);
        resize();

        class Particle {
            constructor(x, y, color) {
                this.x = x;
                this.y = y;
                this.color = color;
                const angle = Math.random() * Math.PI * 2;
                const speed = Math.random() * 5 + 1.5;
                this.vx = Math.cos(angle) * speed;
                this.vy = Math.sin(angle) * speed;
                this.alpha = 1;
                this.decay = Math.random() * 0.015 + 0.01;
            }
            update() {
                this.vx *= 0.98;
                this.vy *= 0.98;
                this.vy += 0.04;
                this.x += this.vx;
                this.y += this.vy;
                this.alpha -= this.decay;
            }
            draw() {
                ctx.save();
                ctx.globalAlpha = this.alpha;
                ctx.fillStyle = this.color;
                ctx.beginPath();
                ctx.arc(this.x, this.y, 2.5, 0, Math.PI * 2);
                ctx.fill();
                ctx.restore();
            }
        }

        const colors = ["#ffd700", "#fb7185", "#38bdf8", "#a855f7", "#fde047"];

        function createFirework(x, y) {
            const color = colors[Math.floor(Math.random() * colors.length)];
            for (let i = 0; i < 55; i++) {
                particles.push(new Particle(x, y, color));
            }
        }

        function animate() {
            ctx.fillStyle = "rgba(9, 13, 22, 0.2)";
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            for (let i = particles.length - 1; i >= 0; i--) {
                particles[i].update();
                particles[i].draw();
                if (particles[i].alpha <= 0) {
                    particles.splice(i, 1);
                }
            }
            requestAnimationFrame(animate);
        }
        animate();
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML_TEMPLATE,
        person_name=FAVOURITE_PERSON_NAME,
        sender_name=YOUR_NAME,
        wishes=SURPRISE_MESSAGES
    )

if __name__ == "__main__":
    app.run(debug=True)