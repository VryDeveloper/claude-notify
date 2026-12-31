"""Textos do popup e do painel em português e inglês.

O texto em português é a chave. Para outro idioma, acrescente um dicionário em
TRADUCOES e o nome dele em IDIOMAS.
"""

from __future__ import annotations

import os
import sys

IDIOMAS = {"auto": "Auto", "en": "English", "pt": "Português"}

TRADUCOES = {
    "en": {
        # popup
        "ferramenta": "a tool",
        "Quer usar {nome}": "Wants to use {nome}",
        "Pedido de permissão": "Permission request",
        "Permitir": "Allow",
        "Sempre": "Always",
        "Negar": "Deny",
        "Motivo, se negar (opcional)": "Reason, if you deny (optional)",
        "O usuário negou pela notificação.": "The user denied this from the notification.",
        "O usuário negou pela notificação: {motivo}": "The user denied this from the notification: {motivo}",
        "Terminei": "Done",
        "Terminei o que você pediu.": "I finished what you asked for.",
        "Enviar": "Send",
        "Resposta rápida (Enter envia)": "Quick reply (Enter to send)",
        "Resposta do usuário pela notificação: {texto}": "User reply from the notification: {texto}",
        "Tenho uma pergunta": "I have a question",
        "Responda no terminal.": "Answer in the terminal.",
        "Estou esperando você": "Waiting for you",
        "Terminei e estou esperando sua resposta no Claude.": "I'm done and waiting for your reply in Claude.",
        "Preciso da sua permissão": "I need your permission",
        "Responda na janela do Claude.": "Answer in the Claude window.",
        "Aviso": "Notice",
        "clique para abrir o Claude · fecha em {segundos}s": "click to open Claude · closes in {segundos}s",
        # painel
        "Avisos do Claude · configuração": "Claude notifications · settings",
        "Idioma": "Language",
        "Avisos ligados": "Notifications on",
        "Tocar som": "Play sound",
        "Som": "Sound",
        "Escolha um som": "Choose a sound",
        "Áudio": "Audio",
        "Todos": "All files",
        "Escolher…": "Browse…",
        "▶ Testar": "▶ Test",
        "Volume (%)": "Volume (%)",
        "Tempo na tela (s)": "Time on screen (s)",
        "Máx. de caracteres": "Max. characters",
        'Campo de resposta rápida no "Terminei"': 'Quick reply field on "Done"',
        "Avisar mesmo com a janela do Claude em foco": "Notify even when the Claude window is focused",
        "Não salvou: {erro}": "Could not save: {erro}",
        "Salvo.": "Saved.",
        " (no ambiente, {nomes} vence o painel)": " (environment overrides the panel: {nomes})",
        "Fechar": "Close",
        "Salvar": "Save",
    }
}


def do_sistema() -> str:
    """"pt" se o sistema estiver em português; senão "en"."""
    if sys.platform == "win32":
        try:
            import ctypes

            # os 10 bits baixos são o idioma, sem a região; 0x16 é português
            lingua = ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF
            return "pt" if lingua == 0x16 else "en"
        except Exception:  # noqa: BLE001, S110
            pass
    for nome in ("LC_ALL", "LC_MESSAGES", "LANG"):
        if os.environ.get(nome):
            return "pt" if os.environ[nome].lower().startswith("pt") else "en"
    return "en"


def traduzir(texto: str, idioma: str | None = None, /, **campos) -> str:
    idioma = (idioma or "auto").lower()[:2]
    if idioma not in IDIOMAS:  # "au" (auto) ou valor desconhecido
        idioma = do_sistema()
    texto = TRADUCOES.get(idioma, {}).get(texto, texto)
    return texto.format(**campos) if campos else texto
