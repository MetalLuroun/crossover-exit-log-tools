# CrossOver exit log tools
A small, offline Python utility library extracted from a CrossOver/Steam game-exit investigation for The Great Ace Attorney Chronicles (TGAAC).

- `exit_history.game_history(text)` parses matching Steam process-log launch and exit events supplied as text.
- `render_option.change_contents(data, desired)` returns a modified INI byte string, changing only the unique `[CPU]` `RenderingThread=ON/OFF` entry. It rejects missing, ambiguous, or unexpected formats.

Both functions operate on caller-supplied values only. They do not read or modify installed games, start or stop processes, access accounts, or connect to the network. A recorded zero exit code means Steam recorded a normal process exit, not independent proof of saved progress. No game files, graphics, logs, or other third-party assets are included.

Run synthetic tests using Python 3:

```sh
python3 -m unittest -v
```
