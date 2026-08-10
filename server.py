import http.server
import socketserver
import os
import sys

PORT = 8000

class NoCacheHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

def run_server():
    # Make sure we are in the directory of the script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    handler = NoCacheHTTPRequestHandler
    
    # Allow port reuse immediately
    socketserver.TCPServer.allow_reuse_address = True
    
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"\n=========================================")
        print(f"  Stopwatch App Server Running Local   ")
        print(f"  URL: http://localhost:{PORT}         ")
        print(f"  Press Ctrl+C to stop the server      ")
        print(f"=========================================\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped gracefully.")
            sys.exit(0)

if __name__ == "__main__":
    run_server()
