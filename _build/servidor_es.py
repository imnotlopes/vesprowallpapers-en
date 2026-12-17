# Teste local do site es (igual ao que a Vercel monta com _build/vercel_es.sh): páginas de es/ + assets/ e favicon.ico da raiz.
# Uso: python _build/servidor_es.py [porta]   (padrão 5184)
import http.server, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTA = int(os.environ.get('PORT') or (sys.argv[1] if len(sys.argv) > 1 else 5184))

class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, caminho):
        p = caminho.split('?', 1)[0].split('#', 1)[0]
        base = RAIZ if (p.startswith('/assets/') or p == '/favicon.ico') else os.path.join(RAIZ, 'es')
        rel = http.server.SimpleHTTPRequestHandler.translate_path(self, p)
        rel = os.path.relpath(rel, os.getcwd())
        return os.path.join(base, rel)

os.chdir(RAIZ)
http.server.test(HandlerClass=Handler, port=PORTA, bind='127.0.0.1')
