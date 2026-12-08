"""
IAPLAY Studio - Pacote de modelos TTS.

Este arquivo deixa o pacote vazio de proposito.

Por que: o `wgp.py` carrega cada familia de modelo sob demanda via
`importlib.import_module(...)` dentro de `map_family_handlers()`, com
tratamento de excecao por familia. Importar handlers aqui no `__init__`
forcava o carregamento de TODAS as familias no startup; quando o IAPLAY
removeu as familias nao usadas (ace_step, chatterbox, index_tts2, etc.),
um import quebrado aqui derrubaria o pacote inteiro e, com ele, o YuE2.

Manter este `__init__` vazio garante que apenas o handler do YuE2 seja
carregado quando o motor realmente precisar dele.
"""
