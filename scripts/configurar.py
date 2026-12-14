"""Painel de configuração do avisos-popup.

Grava ~/.claude/avisos-popup.json, que o avisar.py lê a cada aviso (não precisa
reiniciar o Claude). Variáveis CLAUDE_AVISOS_* no ambiente continuam vencendo.
"""

from __future__ import annotations

import json
import os
import tkinter as tk
from tkinter import filedialog

from avisar import CONFIG, CORES, PASTA_SONS, arquivo_som, ler_config, tocar_som

EXTENSOES = (".wav", ".mp3")


def sons_do_plugin() -> list[str]:
    try:
        return sorted(n for n in os.listdir(PASTA_SONS) if n.lower().endswith(EXTENSOES))
    except OSError:
        return []


def main() -> None:
    cfg = ler_config()
    raiz = tk.Tk()
    raiz.title("Avisos do Claude · configuração")
    raiz.configure(bg=CORES["fundo"], padx=18, pady=14)
    raiz.resizable(False, False)

    estilo = {"bg": CORES["fundo"], "fg": CORES["texto"]}
    marca = {
        **estilo,
        "selectcolor": CORES["codigo"],
        "activebackground": CORES["fundo"],
        "activeforeground": CORES["texto"],
        "anchor": "w",
    }
    barra = {
        **estilo,
        "orient": "horizontal",
        "length": 260,
        "highlightthickness": 0,
        "troughcolor": CORES["codigo"],
        "activebackground": CORES["laranja"],
    }

    def num(chave: str, padrao: int) -> int:
        try:
            return int(cfg.get(chave, padrao))
        except (TypeError, ValueError):
            return padrao

    ligado = tk.BooleanVar(value=num("desligar", 0) != 1)
    com_som = tk.BooleanVar(value=num("som", 1) != 0)
    resposta = tk.BooleanVar(value=num("resposta", 1) != 0)
    sempre = tk.BooleanVar(value=num("sempre", 0) == 1)
    volume = tk.IntVar(value=num("volume", 100))
    tempo = tk.IntVar(value=num("tempo", 20))
    limite = tk.IntVar(value=num("limite", 140))

    opcoes = sons_do_plugin()
    atual = str(cfg.get("som_arquivo") or "aviso.wav")
    if atual not in opcoes:
        opcoes.append(atual)
    som = tk.StringVar(value=atual)

    linha = 0

    def rotulo(texto: str) -> None:
        nonlocal linha
        tk.Label(raiz, text=texto, **estilo, anchor="w").grid(
            row=linha, column=0, sticky="w", pady=4, padx=(0, 12)
        )

    def proxima() -> None:
        nonlocal linha
        linha += 1

    tk.Checkbutton(raiz, text="Avisos ligados", variable=ligado, **marca).grid(
        row=linha, column=0, columnspan=2, sticky="w"
    )
    proxima()
    tk.Checkbutton(raiz, text="Tocar som", variable=com_som, **marca).grid(
        row=linha, column=0, columnspan=2, sticky="w"
    )
    proxima()

    rotulo("Som")
    caixa_som = tk.Frame(raiz, bg=CORES["fundo"])
    caixa_som.grid(row=linha, column=1, sticky="w")
    menu = tk.OptionMenu(caixa_som, som, *opcoes)
    menu.configure(
        bg=CORES["codigo"], fg=CORES["texto"], activebackground=CORES["neutro"],
        activeforeground=CORES["texto"], highlightthickness=0, width=18, anchor="w",
    )
    menu["menu"].configure(bg=CORES["codigo"], fg=CORES["texto"])
    menu.pack(side="left")

    def procurar() -> None:
        caminho = filedialog.askopenfilename(
            parent=raiz, title="Escolha um som",
            filetypes=[("Áudio", "*.wav *.mp3"), ("Todos", "*.*")],
        )
        if caminho:
            caminho = os.path.normpath(caminho)
            menu["menu"].add_command(label=caminho, command=tk._setit(som, caminho))
            som.set(caminho)

    def botao(pai, texto: str, cor: str, acao) -> tk.Button:
        return tk.Button(
            pai, text=texto, command=acao, bg=CORES[cor], fg="#ffffff",
            activebackground=CORES[cor], activeforeground="#ffffff",
            relief="flat", padx=10, pady=3, cursor="hand2",
        )

    botao(caixa_som, "Escolher…", "neutro", procurar).pack(side="left", padx=(6, 0))
    botao(caixa_som, "▶ Testar", "laranja",
          lambda: tocar_som(arquivo_som(som.get()), volume.get())).pack(side="left", padx=(6, 0))
    proxima()

    for texto, var, de, ate, passo in (
        ("Volume (%)", volume, 0, 100, 5),
        ("Tempo na tela (s)", tempo, 5, 20, 1),
        ("Máx. de caracteres", limite, 40, 400, 10),
    ):
        rotulo(texto)
        tk.Scale(raiz, variable=var, from_=de, to=ate, resolution=passo, **barra).grid(
            row=linha, column=1, sticky="w"
        )
        proxima()

    tk.Checkbutton(
        raiz, text='Campo de resposta rápida no "Terminei"', variable=resposta, **marca
    ).grid(row=linha, column=0, columnspan=2, sticky="w")
    proxima()
    tk.Checkbutton(
        raiz, text="Avisar mesmo com a janela do Claude em foco", variable=sempre, **marca
    ).grid(row=linha, column=0, columnspan=2, sticky="w")
    proxima()

    situacao = tk.Label(raiz, text="", bg=CORES["fundo"], fg=CORES["fraco"], anchor="w")
    situacao.grid(row=linha, column=0, columnspan=2, sticky="w", pady=(8, 0))
    proxima()

    def salvar() -> None:
        novo = {
            "desligar": 0 if ligado.get() else 1,
            "som": 1 if com_som.get() else 0,
            "som_arquivo": som.get(),
            "volume": volume.get(),
            "tempo": tempo.get(),
            "limite": limite.get(),
            "resposta": 1 if resposta.get() else 0,
            "sempre": 1 if sempre.get() else 0,
        }
        try:
            os.makedirs(os.path.dirname(CONFIG), exist_ok=True)
            temp = CONFIG + ".tmp"
            with open(temp, "w", encoding="utf-8") as f:
                json.dump(novo, f, ensure_ascii=False, indent=2)
            os.replace(temp, CONFIG)  # troca atômica: um aviso nunca lê o arquivo pela metade
        except OSError as erro:
            situacao.configure(text=f"Não salvou: {erro}", fg=CORES["vermelho"])
            return
        vencem = [n for n in os.environ if n.startswith("CLAUDE_AVISOS_") and n != "CLAUDE_AVISOS_PYTHON"]
        aviso = f" (no ambiente, {', '.join(vencem)} vence o painel)" if vencem else ""
        situacao.configure(text="Salvo." + aviso, fg=CORES["verde"])

    rodape = tk.Frame(raiz, bg=CORES["fundo"])
    rodape.grid(row=linha, column=0, columnspan=2, sticky="e", pady=(10, 0))
    botao(rodape, "Fechar", "neutro", raiz.destroy).pack(side="right", padx=(6, 0))
    botao(rodape, "Salvar", "verde", salvar).pack(side="right")

    raiz.bind("<Escape>", lambda _e: raiz.destroy())
    raiz.mainloop()


if __name__ == "__main__":
    main()
