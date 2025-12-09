import os
import sys

# Caminho da raiz do projeto (store_api_eduardo)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Adiciona ao sys.path para que "app" seja encontrado
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)
