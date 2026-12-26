# Teste local do site it (igual ao que a Vercel monta com _build/vercel_it.sh): páginas de it/ + assets/ e favicon.ico da raiz.
# Uso: python _build/servidor_it.py [porta]   (padrão 5187)
import http.server, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTA = int(os.environ.get('PORT') or (sys.argv[1] if len(sys.argv) > 1 else 5187))

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, caminho):
        p = caminho.split('?', 1)[0].split('#', 1)[0]
        base = RAIZ if (p.startswith('/assets/') or p == '/favicon.ico') else os.path.join(RAIZ, 'it')
        rel = http.server.SimpleHTTPRequestHandler.translate_path(self, p)
        rel = os.path.relpath(rel, os.getcwd())
        return os.path.join(base, rel)

os.chdir(RAIZ)
http.server.test(HandlerClass=Handler, port=PORTA, bind='127.0.0.1')
