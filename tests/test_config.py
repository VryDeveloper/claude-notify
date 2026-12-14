"""Roda com: python tests/test_config.py"""
import json, os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), os.pardir, "scripts"))
import avisar

with tempfile.TemporaryDirectory() as d:
    avisar.CONFIG = os.path.join(d, "c.json")
    with open(avisar.CONFIG, "w") as f:
        json.dump({"volume": 40, "som_arquivo": "hey_listen.mp3", "sempre": 1}, f)
    os.environ.pop("CLAUDE_AVISOS_VOLUME", None)
    assert avisar.env_int("CLAUDE_AVISOS_VOLUME", 100) == 40          # painel
    assert avisar.opcao("CLAUDE_AVISOS_SEMPRE") == "1"
    assert avisar.env_int("CLAUDE_AVISOS_TEMPO", 20) == 20            # padrão
    os.environ["CLAUDE_AVISOS_VOLUME"] = "70"
    assert avisar.env_int("CLAUDE_AVISOS_VOLUME", 100) == 70          # ambiente vence
    assert avisar.arquivo_som("hey_listen.mp3") == os.path.join(avisar.PASTA_SONS, "hey_listen.mp3")
    assert avisar.arquivo_som(None).endswith("aviso.wav")
    assert avisar.arquivo_som(d) == d
print("ok")
