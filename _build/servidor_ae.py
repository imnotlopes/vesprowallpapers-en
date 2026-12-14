# Teste local do site ae (igual ao que a Vercel monta com _build/vercel_ae.sh): páginas de ae/ + assets/ e favicon.ico da raiz.
# Uso: python _build/servidor_ae.py [porta]   (padrão 5183)
import http.server, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTA = int(os.environ.get('PORT') or (sys.argv[1] if len(sys.argv) > 1 else 5183))

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, caminho):
        p = caminho.split('?', 1)[0].split('#', 1)[0]
        base = RAIZ if (p.startswith('/assets/') or p == '/favicon.ico') else os.path.join(RAIZ, 'ae')
        rel = http.server.SimpleHTTPRequestHandler.translate_path(self, p)
        rel = os.path.relpath(rel, os.getcwd())
        return os.path.join(base, rel)

os.chdir(RAIZ)
http.server.test(HandlerClass=Handler, port=PORTA, bind='127.0.0.1')
