from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>For Mahi ✨</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&family=Montserrat:wght@300;400;500&family=Dancing+Script:wght@600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --primary-purple: #8A2BE2;
            --light-purple: #9370DB;
            --dark-purple: #4B0082;
            --neon-purple: #BF40BF;
            --soft-purple: #E6E6FA;
            --book-green: #2E8B57;
            --book-light: #3CB371;
            --book-dark: #228B22;
            --white: #FFFFFF;
            --black: #0A0A0A;
            --gray: #2D2D2D;
            --glass: rgba(255, 255, 255, 0.1);
            --glass-dark: rgba(0, 0, 0, 0.2);
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Poppins', sans-serif;
            background: var(--black);
            color: var(--white);
            min-height: 100vh;
            overflow-x: hidden;
            position: relative;
        }

        /* ===== PAGE 1: ANIMATED BACKGROUND SCREEN ===== */
        #page1 {
            position: fixed;
            width: 100%;
            height: 100vh;
            top: 0;
            left: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 100;
            transition: opacity 1.2s cubic-bezier(0.4, 0, 0.2, 1);
            backdrop-filter: blur(5px);
        }

        /* Animated Gradient Background */
        .gradient-bg {
            position: absolute;
            width: 100%;
            height: 100%;
            background: linear-gradient(
                135deg,
                var(--black) 0%,
                var(--dark-purple) 25%,
                var(--black) 50%,
                var(--dark-purple) 75%,
                var(--black) 100%
            );
            background-size: 400% 400%;
            animation: gradientFlow 20s ease infinite;
            opacity: 0.9;
            filter: blur(20px);
        }

        @keyframes gradientFlow {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }

        /* Floating Particles */
        .particles-container {
            position: absolute;
            width: 100%;
            height: 100%;
        }

        .particle {
            position: absolute;
            background: var(--neon-purple);
            border-radius: 50%;
            pointer-events: none;
            opacity: 0.7;
            animation: floatParticle 8s ease-in-out infinite;
        }

        @keyframes floatParticle {
            0%, 100% { 
                transform: translate(0, 0) scale(1); 
                opacity: 0.3; 
            }
            25% { 
                transform: translate(20px, -30px) scale(1.2); 
                opacity: 0.7; 
            }
            50% { 
                transform: translate(-15px, 20px) scale(0.8); 
                opacity: 0.5; 
            }
            75% { 
                transform: translate(25px, 15px) scale(1.1); 
                opacity: 0.6; 
            }
        }

        /* Glass Message Box */
        .message-box {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            padding: 60px 50px;
            max-width: 500px;
            width: 90%;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 
                0 20px 60px rgba(138, 43, 226, 0.3),
                0 0 0 1px rgba(255, 255, 255, 0.05),
                inset 0 0 40px rgba(255, 255, 255, 0.05);
            position: relative;
            overflow: hidden;
            animation: floatBox 6s ease-in-out infinite;
            transform-style: preserve-3d;
        }

        @keyframes floatBox {
            0%, 100% { transform: translateY(0px) rotateX(0deg); }
            50% { transform: translateY(-20px) rotateX(2deg); }
        }

        .message-box::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 1px;
            background: linear-gradient(90deg, 
                transparent, 
                var(--neon-purple), 
                transparent);
        }

        .message-box::after {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, 
                transparent, 
                rgba(255, 255, 255, 0.1), 
                transparent);
            animation: shimmer 3s infinite;
        }

        @keyframes shimmer {
            0% { left: -100%; }
            100% { left: 100%; }
        }

        .message-title {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, var(--white), var(--soft-purple));
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
            margin-bottom: 20px;
            letter-spacing: 1px;
            text-shadow: 0 5px 15px rgba(138, 43, 226, 0.3);
            position: relative;
            display: inline-block;
        }

        .message-title::after {
            content: '✨';
            position: absolute;
            right: -40px;
            top: 50%;
            transform: translateY(-50%);
            animation: sparkle 2s ease-in-out infinite;
        }

        @keyframes sparkle {
            0%, 100% { opacity: 0.5; transform: translateY(-50%) scale(1); }
            50% { opacity: 1; transform: translateY(-50%) scale(1.2); }
        }

        .message-subtitle {
            font-family: 'Montserrat', sans-serif;
            font-size: 1.2rem;
            color: var(--soft-purple);
            margin-bottom: 50px;
            font-weight: 300;
            letter-spacing: 3px;
            text-transform: uppercase;
            opacity: 0.9;
        }

        /* Next Button */
        .next-btn {
            background: linear-gradient(135deg, var(--primary-purple), var(--neon-purple));
            color: var(--white);
            border: none;
            padding: 18px 50px;
            font-size: 1.3rem;
            font-weight: 600;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
            letter-spacing: 1px;
            text-transform: uppercase;
            box-shadow: 
                0 10px 30px rgba(138, 43, 226, 0.4),
                0 0 0 2px rgba(255, 255, 255, 0.1);
            font-family: 'Poppins', sans-serif;
        }

        .next-btn:hover {
            transform: translateY(-5px) scale(1.05);
            box-shadow: 
                0 15px 40px rgba(138, 43, 226, 0.6),
                0 0 0 3px rgba(255, 255, 255, 0.2);
            letter-spacing: 2px;
        }

        .next-btn:active {
            transform: translateY(-2px) scale(1.02);
        }

        .next-btn::after {
            content: '→';
            margin-left: 10px;
            display: inline-block;
            transition: transform 0.3s ease;
        }

        .next-btn:hover::after {
            transform: translateX(5px);
        }

        .next-btn::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, 
                transparent, 
                rgba(255, 255, 255, 0.2), 
                transparent);
            transition: left 0.5s ease;
        }

        .next-btn:hover::before {
            left: 100%;
        }

        /* ===== PAGE 2: BOOK COVER ===== */
        #page2 {
            position: fixed;
            width: 100%;
            height: 100vh;
            top: 0;
            left: 0;
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 90;
            opacity: 0;
            transition: opacity 1s ease;
            background: linear-gradient(135deg, #0A0A0A, #1A1A2E);
        }

        .book-container {
            width: 100%;
            max-width: 500px;
            height: 700px;
            perspective: 2000px;
        }

        .book-cover {
            width: 100%;
            height: 100%;
            background: linear-gradient(145deg, var(--book-green), var(--book-light));
            border-radius: 20px;
            position: relative;
            transform-style: preserve-3d;
            animation: bookGlow 4s ease-in-out infinite;
            box-shadow: 
                0 30px 60px rgba(0, 0, 0, 0.5),
                inset 0 0 0 1px rgba(255, 255, 255, 0.1),
                inset 0 0 60px rgba(0, 0, 0, 0.2);
            cursor: pointer;
            transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
        }

        @keyframes bookGlow {
            0%, 100% { box-shadow: 0 30px 60px rgba(0, 0, 0, 0.5); }
            50% { box-shadow: 0 30px 60px rgba(46, 139, 87, 0.4); }
        }

        .book-cover:hover {
            transform: translateY(-10px) rotateX(5deg);
        }

        .cover-content {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            text-align: center;
            width: 80%;
            z-index: 2;
        }

        .book-title {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 700;
            color: var(--white);
            margin-bottom: 30px;
            line-height: 1.3;
            text-shadow: 
                2px 2px 4px rgba(0, 0, 0, 0.3),
                0 0 20px rgba(255, 255, 255, 0.1);
            position: relative;
            padding-bottom: 20px;
        }

        .book-title::after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 25%;
            width: 50%;
            height: 3px;
            background: linear-gradient(90deg, transparent, var(--white), transparent);
        }

        .for-mahi {
            font-family: 'Dancing Script', cursive;
            font-size: 2.5rem;
            color: #FFD700;
            margin-bottom: 60px;
            font-weight: 700;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
            animation: gentlePulse 3s ease-in-out infinite;
        }

        @keyframes gentlePulse {
            0%, 100% { opacity: 0.9; transform: scale(1); }
            50% { opacity: 1; transform: scale(1.05); }
        }

        .from-sudeep {
            font-family: 'Dancing Script', cursive;
            font-size: 2.2rem;
            color: var(--white);
            margin-top: 80px;
            font-weight: 600;
            opacity: 0.9;
            letter-spacing: 2px;
        }

        /* Bottom Right Next Button */
        .cover-next-btn {
            position: absolute;
            bottom: 40px;
            right: 40px;
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            color: var(--white);
            border: none;
            padding: 12px 30px;
            font-size: 1rem;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Poppins', sans-serif;
            font-weight: 500;
            letter-spacing: 1px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .cover-next-btn:hover {
            background: rgba(255, 255, 255, 0.2);
            transform: translateX(5px);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
        }

        .cover-next-btn i {
            transition: transform 0.3s ease;
        }

        .cover-next-btn:hover i {
            transform: translateX(5px);
        }

        /* ===== PAGE 3: MESSAGE CONTENT ===== */
        #page3 {
            position: fixed;
            width: 100%;
            height: 100vh;
            top: 0;
            left: 0;
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 80;
            opacity: 0;
            transition: opacity 1s ease;
            background: linear-gradient(135deg, #0A0A0A, #1A1A2E);
            padding: 20px;
        }

        .message-book {
            background: rgba(255, 255, 255, 0.95);
            width: 100%;
            max-width: 800px;
            height: 80vh;
            border-radius: 20px;
            padding: 50px;
            overflow-y: auto;
            position: relative;
            box-shadow: 
                0 40px 80px rgba(0, 0, 0, 0.4),
                inset 0 0 0 1px rgba(0, 0, 0, 0.1);
            animation: pageAppear 1s ease-out;
        }

        @keyframes pageAppear {
            from {
                opacity: 0;
                transform: translateY(50px) scale(0.9);
            }
            to {
                opacity: 1;
                transform: translateY(0) scale(1);
            }
        }

        .message-book::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 10px;
            background: linear-gradient(90deg, 
                var(--book-green), 
                var(--book-light), 
                var(--book-green));
            border-radius: 20px 20px 0 0;
        }

        .message-content {
            color: #333;
            font-family: 'Montserrat', sans-serif;
            font-size: 1.3rem;
            line-height: 1.8;
            text-align: justify;
        }

        .message-content p {
            margin-bottom: 25px;
            padding-left: 20px;
            border-left: 3px solid transparent;
            transition: border-color 0.3s ease;
            position: relative;
        }

        .message-content p:hover {
            border-left-color: var(--primary-purple);
        }

        .message-content p::before {
            content: '❀';
            position: absolute;
            left: -10px;
            top: 0;
            color: var(--book-green);
            opacity: 0;
            transition: opacity 0.3s ease;
        }

        .message-content p:hover::before {
            opacity: 1;
        }

        .highlight-text {
            background: linear-gradient(120deg, 
                rgba(138, 43, 226, 0.1) 0%, 
                rgba(147, 112, 219, 0.1) 100%);
            padding: 15px 25px;
            border-radius: 15px;
            margin: 30px 0;
            border-left: 4px solid var(--primary-purple);
            font-style: italic;
            font-weight: 500;
            color: #222;
            position: relative;
            overflow: hidden;
        }

        .highlight-text::after {
            content: '💫';
            position: absolute;
            right: 20px;
            top: 50%;
            transform: translateY(-50%);
            opacity: 0.3;
        }

        .signature-box {
            text-align: right;
            margin-top: 60px;
            padding-top: 30px;
            border-top: 2px solid rgba(0, 0, 0, 0.1);
        }

        .signature-name {
            font-family: 'Dancing Script', cursive;
            font-size: 2.8rem;
            color: var(--primary-purple);
            margin-bottom: 10px;
        }

        .signature-heart {
            color: #FF6B6B;
            font-size: 2rem;
            animation: heartbeat 1.5s ease-in-out infinite;
        }

        /* ===== PAGE TRANSITIONS ===== */
        .page-transition {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: var(--primary-purple);
            z-index: 1000;
            transform: translateX(100%);
        }

        .slide-transition {
            animation: slideTransition 1.2s cubic-bezier(0.4, 0, 0.2, 1);
        }

        @keyframes slideTransition {
            0% { transform: translateX(-100%); }
            50% { transform: translateX(0); }
            100% { transform: translateX(100%); }
        }

        /* ===== RESPONSIVE ===== */
        @media (max-width: 768px) {
            .message-title { font-size: 2.5rem; }
            .book-title { font-size: 2.5rem; }
            .message-box { padding: 40px 30px; }
            .book-container { height: 600px; max-width: 90%; }
            .message-book { padding: 30px; height: 70vh; }
            .message-content { font-size: 1.1rem; }
        }

        @media (max-width: 480px) {
            .message-title { font-size: 2rem; }
            .book-title { font-size: 2rem; }
            .for-mahi { font-size: 1.8rem; }
            .from-sudeep { font-size: 1.6rem; }
            .next-btn { padding: 15px 40px; font-size: 1.1rem; }
            .cover-next-btn { bottom: 20px; right: 20px; }
        }
    </style>
</head>
<body>
    <!-- Page Transition Overlay -->
    <div class="page-transition" id="pageTransition"></div>

    <!-- PAGE 1: Animated Background with Message -->
    <div id="page1">
        <div class="gradient-bg"></div>
        <div class="particles-container" id="particles"></div>
        
        <div class="message-box">
            <h1 class="message-title">A Message</h1>
            <p class="message-subtitle">From Sudeep</p>
            <button class="next-btn" id="firstNextBtn">NEXT</button>
        </div>
    </div>

    <!-- PAGE 2: Book Cover -->
    <div id="page2">
        <div class="book-container">
            <div class="book-cover">
                <div class="cover-content">
                    <h1 class="book-title">What I Thought<br>About You</h1>
                    <div class="for-mahi">For Mahi</div>
                    <div class="from-sudeep">- From Sudeep</div>
                </div>
                <button class="cover-next-btn" id="secondNextBtn">
                    Turn Page <i class="fas fa-arrow-right"></i>
                </button>
            </div>
        </div>
    </div>

    <!-- PAGE 3: Message Content -->
    <div id="page3">
        <div class="message-book">
            <div class="message-content">
                <p>Hey you,</p>
                
                <p>Just wanted to take a moment to say this - you're genuinely one of the best people I've come across. There's this rare authenticity about you that's hard to find these days.</p>
                
                <div class="highlight-text">
                    You've got a heart that's so much bigger than you realize. The way you care, the way you feel things deeply - it's not a weakness, it's your superpower.
                </div>
                
                <p>I've noticed how sensitive you can be, and honestly? It's beautiful. In a world where everyone's trying to be tough and unbreakable, you're out here feeling everything authentically. That takes real strength.</p>
                
                <p>And about how everyone has their own way of expressing themselves - you're absolutely right. Your way might be quieter, more thoughtful, or different from others, but that's what makes you, you. It's perfect as it is.</p>
                
                <p>Your sensitivity lets you understand people on levels others can't reach. You notice the unspoken words, the hidden meanings, the quiet struggles. That's a gift, not a burden.</p>
                
                <div class="highlight-text">
                    Never apologize for feeling deeply. Never shrink yourself to make others comfortable. Your way of being in this world is exactly what it needs.
                </div>
                
                <p>Just know that you're appreciated exactly as you are. Your kind of magic isn't for everyone to understand, but those who do - they're the lucky ones.</p>
                
                <p>Keep being you. Keep feeling. Keep caring. The world needs more of that energy.</p>
                
                <div class="signature-box">
                    <div class="signature-name">Sudeep</div>
                    <div>With all my heart <span class="signature-heart">♥</span></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Create floating particles
        function createParticles() {
            const container = document.getElementById('particles');
            for (let i = 0; i < 30; i++) {
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.width = Math.random() * 15 + 5 + 'px';
                particle.style.height = particle.style.width;
                particle.style.left = Math.random() * 100 + '%';
                particle.style.top = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 5 + 's';
                particle.style.opacity = Math.random() * 0.5 + 0.3;
                particle.style.background = `rgba(${Math.random() * 100 + 155}, ${Math.random() * 100}, 255, 0.7)`;
                container.appendChild(particle);
            }
        }

        // Page navigation functions
        function createPageTransition(callback) {
            const transition = document.getElementById('pageTransition');
            transition.classList.add('slide-transition');
            
            transition.addEventListener('animationend', () => {
                transition.classList.remove('slide-transition');
                if (callback) callback();
            });
        }

        // Go to Page 2 (Book Cover)
        document.getElementById('firstNextBtn').addEventListener('click', function() {
            createPageTransition(() => {
                document.getElementById('page1').style.opacity = '0';
                setTimeout(() => {
                    document.getElementById('page1').style.display = 'none';
                    document.getElementById('page2').style.display = 'flex';
                    setTimeout(() => {
                        document.getElementById('page2').style.opacity = '1';
                    }, 50);
                }, 800);
            });
        });

        // Go to Page 3 (Message Content)
        document.getElementById('secondNextBtn').addEventListener('click', function() {
            // Book opening animation
            const book = document.querySelector('.book-cover');
            book.style.transform = 'rotateY(180deg) scale(0.9)';
            book.style.opacity = '0.7';
            book.style.animation = 'none';
            
            setTimeout(() => {
                createPageTransition(() => {
                    document.getElementById('page2').style.opacity = '0';
                    setTimeout(() => {
                        document.getElementById('page2').style.display = 'none';
                        document.getElementById('page3').style.display = 'flex';
                        setTimeout(() => {
                            document.getElementById('page3').style.opacity = '1';
                            
                            // Scroll animation for message content
                            const messageBook = document.querySelector('.message-book');
                            messageBook.style.animation = 'pageAppear 1s ease-out';
                            
                            // Animate paragraphs one by one
                            const paragraphs = document.querySelectorAll('.message-content p, .highlight-text');
                            paragraphs.forEach((p, index) => {
                                setTimeout(() => {
                                    p.style.opacity = '0';
                                    p.style.transform = 'translateY(20px)';
                                    p.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
                                    setTimeout(() => {
                                        p.style.opacity = '1';
                                        p.style.transform = 'translateY(0)';
                                    }, 100);
                                }, index * 200);
                            });
                        }, 50);
                    }, 800);
                });
            }, 600);
        });

        // Mouse move effect for particles
        document.addEventListener('mousemove', (e) => {
            const particles = document.querySelectorAll('.particle');
            const mouseX = e.clientX / window.innerWidth;
            const mouseY = e.clientY / window.innerHeight;
            
            particles.forEach((particle, i) => {
                const speed = (i + 1) * 0.02;
                const x = (mouseX - 0.5) * 100 * speed;
                const y = (mouseY - 0.5) * 100 * speed;
                
                particle.style.transform = `translate(${x}px, ${y}px)`;
            });
        });

        // Initialize
        window.addEventListener('load', () => {
            createParticles();
            
            // Add some initial animations
            const messageBox = document.querySelector('.message-box');
            setTimeout(() => {
                messageBox.style.animation = 'floatBox 6s ease-in-out infinite';
            }, 1000);
        });

        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ') {
                const page1 = document.getElementById('page1');
                const page2 = document.getElementById('page2');
                const page3 = document.getElementById('page3');
                
                if (getComputedStyle(page1).display !== 'none') {
                    document.getElementById('firstNextBtn').click();
                } else if (getComputedStyle(page2).display !== 'none') {
                    document.getElementById('secondNextBtn').click();
                }
            }
            
            // Left arrow to go back (optional)
            if (e.key === 'ArrowLeft') {
                const page2 = document.getElementById('page2');
                const page3 = document.getElementById('page3');
                
                if (getComputedStyle(page3).display !== 'none') {
                    // Go back to page 2
                    createPageTransition(() => {
                        document.getElementById('page3').style.opacity = '0';
                        setTimeout(() => {
                            document.getElementById('page3').style.display = 'none';
                            document.getElementById('page2').style.display = 'flex';
                            setTimeout(() => {
                                document.getElementById('page2').style.opacity = '1';
                                // Reset book animation
                                const book = document.querySelector('.book-cover');
                                book.style.transform = 'translateY(0) rotateX(0)';
                                book.style.opacity = '1';
                                book.style.animation = 'bookGlow 4s ease-in-out infinite';
                            }, 50);
                        }, 800);
                    });
                } else if (getComputedStyle(page2).display !== 'none') {
                    // Go back to page 1
                    createPageTransition(() => {
                        document.getElementById('page2').style.opacity = '0';
                        setTimeout(() => {
                            document.getElementById('page2').style.display = 'none';
                            document.getElementById('page1').style.display = 'flex';
                            setTimeout(() => {
                                document.getElementById('page1').style.opacity = '1';
                            }, 50);
                        }, 800);
                    });
                }
            }
        });

        // Add button hover effects
        const firstNextBtn = document.getElementById('firstNextBtn');
        firstNextBtn.addEventListener('mouseenter', () => {
            firstNextBtn.style.transform = 'translateY(-5px) scale(1.05)';
        });

        firstNextBtn.addEventListener('mouseleave', () => {
            firstNextBtn.style.transform = 'translateY(0) scale(1)';
        });

        const secondNextBtn = document.getElementById('secondNextBtn');
        secondNextBtn.addEventListener('mouseenter', () => {
            secondNextBtn.style.transform = 'translateX(5px)';
            secondNextBtn.querySelector('i').style.transform = 'translateX(5px)';
        });

        secondNextBtn.addEventListener('mouseleave', () => {
            secondNextBtn.style.transform = 'translateX(0)';
            secondNextBtn.querySelector('i').style.transform = 'translateX(0)';
        });

        // Also allow clicking the book cover to go to next page
        document.querySelector('.book-cover').addEventListener('click', function() {
            document.getElementById('secondNextBtn').click();
        });
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
