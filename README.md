# Claude Notify

**Stop missing the moment Claude Code needs you.** A small desktop popup shows up when Claude asks for permission, asks a question or finishes, and you can answer permissions and send the next instruction without going back to the terminal.

[Português](README.pt-BR.md)

![Popup asking for permission, then showing that the task is done with a quick reply](docs/demo.gif)

## What it does

| When Claude... | The popup lets you... |
| --- | --- |
| asks for permission | **Allow**, **Deny** (with an optional reason) or **Always** allow, when Claude Code offers it |
| finishes a task | read a short summary and type a **quick reply**, which becomes the next instruction |
| asks a question | know that it is time to go back to the terminal |
| sends another notification | read it without switching windows |

- **Quiet when you are looking.** On Windows, nothing pops up while the Claude window is focused.
- **Local.** No account and no network calls. Python standard library only.
- **Never blocks Claude for long.** If you ignore it, the popup closes in 20 seconds at most and Claude Code continues as usual.
- **English and Portuguese**, following your system language.

## Install

You need Python 3.9 or later with tkinter. The official Python installers for Windows and macOS include it. On Debian or Ubuntu, run `sudo apt install python3-tk`.

Inside Claude Code:

```text
/plugin install avisos-popup --marketplace VryDeveloper/claude-notify
```

This needs Claude Code 2.1.275 or later. On older versions:

```text
/plugin marketplace add VryDeveloper/claude-notify
/plugin install avisos-popup@claudenotify
```

`avisos-popup` ("popup notices" in Portuguese) is the plugin's install name.

## Where it works

| | Popup and buttons | Hidden while Claude is focused | Click to open the Claude window |
| --- | --- | --- | --- |
| Windows | Yes | Yes | Yes |
| Linux (X11) | Yes | No | No |
| macOS | Not tested yet | No | No |

It works with Claude Code in the terminal and with local Code sessions in Claude Desktop. It does not work in cloud sessions, where hooks run on a server, or in regular Claude chats, which have no hooks.

Tried it on macOS or Wayland? Please [open an issue](https://github.com/VryDeveloper/claude-notify/issues) and say how it went.

## Settings

Run `/avisos-popup:settings` in Claude Code to change the sound, volume, time on screen and language. The panel saves to `~/.claude/avisos-popup.json`, and changes apply from the next popup.

Environment variables override the panel:

| Variable | Default | Effect |
| --- | --- | --- |
| `CLAUDE_AVISOS_IDIOMA` | `auto` | language: `auto`, `en` or `pt` |
| `CLAUDE_AVISOS_TEMPO` | `20` | seconds until the popup closes, from 5 to 20 |
| `CLAUDE_AVISOS_SOM` | `1` | `0` turns the sound off |
| `CLAUDE_AVISOS_SOM_ARQUIVO` | `aviso.wav` | a sound in `assets/`, or the full path of your own `.wav` or `.mp3` |
| `CLAUDE_AVISOS_VOLUME` | `100` | volume, from 0 to 100 |
| `CLAUDE_AVISOS_LIMITE` | `140` | maximum message length in the popup |
| `CLAUDE_AVISOS_RESPOSTA` | `1` | `0` removes the quick reply field |
| `CLAUDE_AVISOS_SEMPRE` | `0` | `1` notifies even when Claude is focused |
| `CLAUDE_AVISOS_DESLIGAR` | `0` | `1` turns everything off |
| `CLAUDE_AVISOS_PYTHON` | | path of the Python to use, if it is not found automatically |

## How it works

[Claude Code hooks](https://code.claude.com/docs/en/hooks) call `scripts/avisar.py`, which opens a tkinter window and returns your choice to Claude. While a permission or "Done" popup is open, Claude waits for it. Any error, or a missing Python, makes the script exit silently so Claude Code shows its normal prompt.

## Contributing

Bug reports, translations and macOS or Linux fixes are welcome.

```sh
git clone https://github.com/VryDeveloper/claude-notify
cd claude-notify
python tests/test_config.py
claude --plugin-dir .
```

To add a language, add a dictionary to `scripts/idioma.py`. Code comments are in Portuguese, but issues and pull requests in English are welcome.

## License

[MIT](LICENSE). Community project, not affiliated with Anthropic.
