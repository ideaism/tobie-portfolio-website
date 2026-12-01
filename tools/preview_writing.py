"""本机预览文章页，不写任何文件：/writing/trust-levels/ 每次打开都现排，其余照 dist/ 端出来。只听 127.0.0.1。

  python tools/preview_writing.py <长文.md> [端口，默认 4188]

文章没上线以前（build.py 的 ARTICLE_LIVE = False），这是看到它的唯一办法；dist/ 里没有它。
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import socket
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build  # noqa: E402


class Server(ThreadingHTTPServer):
    allow_reuse_address = False


class Handler(SimpleHTTPRequestHandler):
    text = None

    def do_GET(self):
        path = self.path.split('?', 1)[0]
        if path.rstrip('/') != f'/{build.ARTICLE["route"]}':
            return super().do_GET()
        if not path.endswith('/'):
            self.send_response(301)
            self.send_header('Location', path + '/')
            return self.end_headers()
        body = build.stamp_images(build.article_page(self.text.read_text(encoding='utf-8'))).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def main():
    if not 2 <= len(sys.argv) <= 3:
        raise SystemExit(__doc__)
    text, port = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) == 3 else 4188
    if not text.is_file():
        raise SystemExit(f'找不到这份文章：{text}')
    with socket.socket() as s:      # Windows 上两个进程能绑同一个端口不报错，先连一下试试
        s.settimeout(0.5)
        if s.connect_ex(('127.0.0.1', port)) == 0:
            raise SystemExit(f'端口 {port} 已经有人在用，换一个：python tools/preview_writing.py <长文.md> <别的端口>')
    Handler.text = text
    print(f'http://127.0.0.1:{port}/{build.ARTICLE["route"]}/', flush=True)
    Server(('127.0.0.1', port), partial(Handler, directory=str(build.OUT))).serve_forever()


if __name__ == '__main__':
    main()
