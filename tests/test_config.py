"""Roda com: python tests/test_config.py"""
import json, os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), os.pardir, "scripts"))
import avisar
import idioma

with tempfile.TemporaryDirectory() as d:
    avisar.CONFIG = os.path.join(d, "c.json")
    with open(avisar.CONFIG, "w") as f:
        json.dump({"volume": 40, "som_arquivo": "aviso.wav", "sempre": 1}, f)
    os.environ.pop("CLAUDE_AVISOS_VOLUME", None)
    assert avisar.env_int("CLAUDE_AVISOS_VOLUME", 100) == 40          # painel
    assert avisar.opcao("CLAUDE_AVISOS_SEMPRE") == "1"
    assert avisar.env_int("CLAUDE_AVISOS_TEMPO", 20) == 20            # padrão
    os.environ["CLAUDE_AVISOS_VOLUME"] = "70"
    assert avisar.env_int("CLAUDE_AVISOS_VOLUME", 100) == 70          # ambiente vence
    assert avisar.arquivo_som("aviso.wav") == os.path.join(avisar.PASTA_SONS, "aviso.wav")
    assert avisar.arquivo_som(None).endswith("aviso.wav")
    assert avisar.arquivo_som(d) == d
    assert avisar.arquivo_som("nao_existe.mp3").endswith("aviso.wav")  # som removido: usa o padrão

# idioma: a escolha vence o sistema, e todo texto usado em t(...) tem tradução
assert idioma.traduzir("Negar", "pt") == "Negar"
assert idioma.traduzir("Negar", "en") == "Deny"
assert idioma.traduzir("Quer usar {nome}", "en", nome="Bash") == "Wants to use Bash"
assert idioma.traduzir("Negar", "auto") == {"pt": "Negar", "en": "Deny"}[idioma.do_sistema()]
import ast

pasta = os.path.dirname(os.path.abspath(avisar.__file__))
for nome in ("avisar.py", "configurar.py"):
    with open(os.path.join(pasta, nome), encoding="utf-8") as f:
        arvore = ast.parse(f.read())
    for no in ast.walk(arvore):
        if isinstance(no, ast.Call) and getattr(no.func, "id", "") == "t" and isinstance(no.args[0], ast.Constant):
            assert no.args[0].value in idioma.TRADUCOES["en"], no.args[0].value

# as decisões que voltam para o Claude, com o popup trocado por uma resposta pronta
class PopupFalso:
    resposta = (None, "")

    def __init__(self, *a, **k):
        pass

    def esperar(self):
        return self.resposta


avisar.Popup = PopupFalso
avisar.marcar_fim = lambda: None
pedido = {"tool_name": "Bash", "tool_input": {"command": "ls"}, "permission_suggestions": [{"type": "x"}]}


def decisao(acao, texto=""):
    PopupFalso.resposta = (acao, texto)
    return avisar.modo_permissao(pedido, 20)["hookSpecificOutput"]["decision"]


for lingua in ("pt", "en"):
    os.environ["CLAUDE_AVISOS_IDIOMA"] = lingua
    assert decisao("permitir") == {"behavior": "allow"}
    assert decisao("sempre")["updatedPermissions"] == [{"type": "x"}]
    assert decisao("negar")["behavior"] == "deny"
    assert decisao("negar", "use {pnpm}")["message"].endswith("use {pnpm}")
    PopupFalso.resposta = ("enviar", "abra o {PR}")
    fim = avisar.modo_fim({"last_assistant_message": "oi"}, 20)
    assert fim["decision"] == "block" and fim["reason"].endswith("abra o {PR}")
    PopupFalso.resposta = (None, "")
    assert avisar.modo_permissao(pedido, 20) is None and avisar.modo_fim({}, 20) is None
print("ok")
