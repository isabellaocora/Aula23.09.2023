import logging
import os

from django.conf import settings
from django.http import Http404
from django.shortcuts import render

logger = logging.getLogger(__name__)

PASTA_IMAGENS = os.path.join(settings.BASE_DIR, 'app', 'static')


def listar_imagens():
  """Return the image file names in the static folder.

  Missing or unreadable directories are logged and treated as empty instead
  of raising, so a misconfigured path never crashes request handling.
  """
  try:
    return os.listdir(PASTA_IMAGENS)
  except OSError:
    logger.exception("Não foi possível listar a pasta de imagens: %s", PASTA_IMAGENS)
    return []


# Create your views here.
def index(request):
  return render(request, "index.html")

def outraspaginas(request, argumento):
  if argumento == "contato":
    return  render(request, "contato.html")

  elif argumento == "sobre":
    return render(request, "sobre.html")

  elif argumento == "pedidos":
    devolver = {
      'titulo_card' : "Murilo ",
      'descricao' : "Murilândia",
      'imagens' : listar_imagens(),
    }
    return render(request, "pedidos.html", devolver)

  raise Http404(f"Página não encontrada: {argumento}")
