from http.server import SimpleHTTPRequestHandler, HTTPServer

server = HTTPServer(('0.0.0.0', 3000), SimpleHTTPRequestHandler)
print("Server running on port 3000")
server.serve_forever()
