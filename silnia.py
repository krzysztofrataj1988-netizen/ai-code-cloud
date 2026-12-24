import http.server
import socketserver

PORT = 8000

HTML_CONTENT = """<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Moja Strona Internetowa</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f4f4f9;
            color: #333;
            display: flex;
            flex-direction: column;
            min-height: 100vh;
        }
        header {
            background-color: #4f46e5;
            color: white;
            text-align: center;
            padding: 2rem;
        }
        main {
            flex: 1;
            max-width: 800px;
            margin: 2rem auto;
            padding: 0 1rem;
            text-align: center;
        }
        footer {
            background-color: #1f2937;
            color: white;
            text-align: center;
            padding: 1rem;
        }
        .btn {
            background-color: #4f46e5;
            color: white;
            padding: 0.75rem 1.5rem;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 1rem;
        }
        .btn:hover {
            background-color: #4338ca;
        }
    </style>
</head>
<body>
    <header>
        <h1>Witaj na mojej stronie!</h1>
        <p>Strona stworzona w całości w języku Python.</p>
    </header>
    <main>
        <h2>O projekcie</h2>
        <p>To jest prosty serwer HTTP uruchomiony za pomocą Pythona, który serwuje tę stronę.</p>
        <button class="btn" onclick="alert('Pozdrowienia z Pythona!')">Kliknij mnie</button>
    </main>
    <footer>
        <p>&copy; 2023 Python Web Server</p>
    </footer>
</body>
</html>
"""

class MyHttpRequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode("utf-8"))

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), MyHttpRequestHandler) as httpd:
        print(f"Serwer działa pod adresem: http://localhost:{PORT}")
        print("Naciśnij Ctrl+C, aby zatrzymać serwer.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass