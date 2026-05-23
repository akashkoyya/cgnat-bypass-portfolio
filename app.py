from flask import Flask, render_template_string

app = Flask(__name__)

HTML_RESUME = '''
<!DOCTYPE html>
<html>
<head>
    <title>Akash Koyya - Network Engineer</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 20px; background: #0f172a; color: #e2e8f0; }
        .container { max-width: 800px; margin: auto; background: #1e293b; padding: 30px; border-radius: 10px; }
        h1 { color: #38bdf8; margin: 0; }
        h2 { color: #38bdf8; border-bottom: 2px solid #38bdf8; padding-bottom: 5px; }
        .tag { background: #334155; padding: 5px 10px; border-radius: 5px; margin: 3px; display: inline-block; }
        .project { background: #0f172a; padding: 15px; border-radius: 8px; margin: 10px 0; border-left: 4px solid #38bdf8; }
        a { color: #38bdf8; text-decoration: none; }
        .live { color: #4ade80; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Akash Koyya</h1>
        <h3>Network Engineer | DevOps Enthusiast</h3>
        <p>📍 India | 📧 akashkoyya@gmail.com | <a href="https://www.linkedin.com/in/akash-koyya-69a90a335/">LinkedIn</a> | <a href="https://github.com/akashkoyya">GitHub</a></p>
        
        <h2>Skills</h2>
        <span class="tag">CCNA</span>
        <span class="tag">Docker</span>
        <span class="tag">Python Flask</span>
        <span class="tag">Ngrok</span>
        <span class="tag">Linux</span>
        <span class="tag">CGNAT Bypass</span>
        <span class="tag">Reverse Tunneling</span>
        <span class="tag">Port Forwarding</span>

        <h2>Featured Project</h2>
        <div class="project">
            <h3>CGNAT Bypass - Live Web Hosting <span class="live">● LIVE</span></h3>
            <p><b>Problem:</b> Mobile ISPs use CGNAT blocking all port forwarding. Traditional hosting impossible.</p>
            <p><b>Solution:</b> Containerized Flask app with Docker. Used Ngrok reverse tunneling to expose local port 5000 to public internet.</p>
            <p><b>Tech Stack:</b> Docker, Python Flask, Ngrok, Linux</p>
            <p><b>Result:</b> Achieved public access from mobile hotspot without static IP. Live at this URL.</p>
        </div>

        <h2>Certifications</h2>
        <p>🎓 Cisco Certified Network Associate (CCNA) - Pursuing</p>
        
        <h2>About</h2>
        <p>Hands-on network engineer specializing in real-world connectivity challenges. I build and deploy solutions where traditional networking fails. Passionate about DevOps and infrastructure automation.</p>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_RESUME)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)