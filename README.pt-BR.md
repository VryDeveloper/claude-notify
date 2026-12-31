# Claude Notify

[English](README.md)

![Popup pedindo permissão e depois avisando que terminou](docs/demo.gif)

Plugin do Claude Code que abre um popup no **canto superior direito da tela** quando o Claude:

- **pede permissão** → botões **Permitir**, **Negar** (com motivo opcional) e **Sempre** (quando o Claude Code oferece "sempre permitir");
- **termina o trabalho** → mostra o resumo da última mensagem e um campo de **resposta rápida**: o que você digitar vira a próxima instrução e ele continua trabalhando;
- **faz uma pergunta** (AskUserQuestion) → avisa para você voltar ao terminal;
- manda outros avisos do Claude Code.

Assim você dá alt+tab, faz outra coisa e é chamado quando precisar.

O popup entra deslizando, fica flutuando de leve (para quando o mouse está em cima), toca um som (`assets/aviso.wav`) e mostra só o começo da mensagem, para não tomar a tela. **Clicar no popup** (fora dos botões e do campo) leva você para a janela do Claude.

**Só quando você não está olhando.** No Windows, se a janela do Claude (o Claude Desktop ou o terminal onde o Claude Code roda) estiver em foco, o popup não aparece e o pedido fica no lugar de sempre. Se você sair da janela depois, o aviso de "estou esperando você" do Claude Code vira um popup.

## Onde funciona

- **Claude Code no terminal** do seu PC: sim.
- **Claude Desktop, sessões de código locais** (aba Code rodando no seu PC): sim, testado. Elas usam o Claude Code do seu PC e os plugins instalados no seu usuário.
- **Sessões na nuvem** (Claude Code na web ou sessões remotas): não, o hook roda no servidor, não no seu PC.
- **Conversas normais do Claude** (aba Chat): não, elas não têm hooks.

## Instalar

Precisa de Python 3.9 ou mais novo com tkinter (já vem no instalador oficial do Python no Windows e no macOS; no Linux: `sudo apt install python3-tk`).

Dentro do Claude Code:

```
/plugin install avisos-popup --marketplace VryDeveloper/claude-notify
```

Ou, para testar a partir de um clone local:

```bash
claude --plugin-dir .
```

## Como funciona

São hooks do Claude Code (`hooks/hooks.json`) que chamam `scripts/avisar.py`:

| Evento | O que o popup faz | Volta para o Claude |
|---|---|---|
| `PermissionRequest` | Permitir / Sempre / Negar | a decisão; se você fechar (✕ ou Esc) ou o tempo acabar, o pedido normal aparece no terminal |
| `Stop` | resumo + resposta rápida | sua resposta como próxima instrução; Ok/Esc só fecha |
| `PreToolUse` (AskUserQuestion) | avisa da pergunta | nada (não bloqueia) |
| `Notification` | aviso simples (ex.: "estou esperando você"), se não houver outro popup aberto | nada (não bloqueia) |

Vários popups (de várias sessões) se empilham sem sobrepor. Qualquer erro, ou falta de Python/tkinter, faz o script sair calado: o Claude segue normal no terminal.

**Atenção:** enquanto um popup de permissão ou de "terminei" está aberto (no máximo 20 s), o Claude espera por ele. Para responder na janela do Claude, clique no popup: ele fecha e leva você para lá.

## Configurar

### Painel

Rode `/avisos-popup:configurar` (ou `/avisos-popup:settings`) no Claude Code para abrir o painel. Nele você escolhe o som (os de `assets/` ou qualquer `.wav`/`.mp3` seu), o volume, o tempo na tela e as demais opções; **Testar** toca o som e **Salvar** grava em `~/.claude/avisos-popup.json`, que vale já no próximo aviso. Para abrir sem o Claude:

```sh
sh scripts/avisar.sh painel
```

### Variáveis de ambiente

No shell ou no `env` do `settings.json` do Claude Code. Quando definidas, vencem o painel:

| Variável | Padrão | Efeito |
|---|---|---|
| `CLAUDE_AVISOS_IDIOMA` | `auto` | idioma do popup e do painel: `auto` (segue o sistema), `pt` ou `en` |
| `CLAUDE_AVISOS_TEMPO` | `20` | segundos até o popup fechar sozinho (de 5 a 20) |
| `CLAUDE_AVISOS_SOM` | `1` | `0` desliga o som |
| `CLAUDE_AVISOS_SOM_ARQUIVO` | `aviso.wav` | nome de um som de `assets/` ou caminho de um `.wav`/`.mp3` seu |
| `CLAUDE_AVISOS_VOLUME` | `100` | volume do som, de 0 a 100 |
| `CLAUDE_AVISOS_LIMITE` | `140` | máximo de caracteres da mensagem mostrados no popup |
| `CLAUDE_AVISOS_RESPOSTA` | `1` | `0` faz o "terminei" ser só um aviso, sem campo de resposta e sem segurar o terminal |
| `CLAUDE_AVISOS_DESLIGAR` | `0` | `1` desliga tudo |
| `CLAUDE_AVISOS_SEMPRE` | `0` | `1` avisa mesmo com a janela do Claude em foco |
| `CLAUDE_AVISOS_PYTHON` | — | caminho do Python a usar, se o automático não achar |

## Som

Os sons do plugin ficam em `assets/` (`aviso.wav` é o padrão, gerado por `assets/gerar_som.py`). Qualquer `.wav` ou `.mp3` posto ali aparece no painel. No Windows o som toca pelo MCI, que aceita os dois formatos e o volume.
