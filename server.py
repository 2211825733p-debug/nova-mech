"""NovaAI Sci-Fi UI Server — Python 3.x 标准库 only"""
import http.server
import socketserver
import os
import sys
import socket

PORT = 8000
DIR = os.path.dirname(os.path.abspath(__file__))


def get_local_ip():
    """获取本机局域网 IP"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return None


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {args[0]}")


def main():
    socketserver.TCPServer.allow_reuse_address = True
    local_ip = get_local_ip()

    with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
        print(f"╔══════════════════════════════════════════╗")
        print(f"║        NovaAI — Mech System              ║")
        print(f"║                                          ║")
        print(f"║  本机访问:                               ║")
        print(f"║  http://localhost:{PORT}                  ║")
        if local_ip:
            print(f"║                                          ║")
            print(f"║  局域网访问 (手机/其他设备):              ║")
            print(f"║  http://{local_ip}:{PORT}                   ║")
        print(f"║                                          ║")
        print(f"║  按 Ctrl+C 停止                          ║")
        print(f"╚══════════════════════════════════════════╝")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            sys.exit(0)


if __name__ == "__main__":
    main()
