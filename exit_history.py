"""Offline Steam exit-history parser for TGAAC. Accepts caller-provided text only."""
import re

WIN_EXE = r"C:\Program Files (x86)\Steam\steamapps\common\TGAAC\TGAAC.exe"
LAUNCH = re.compile(r'^\[([0-9: -]+)\] AppID 1158850 adding PID (\d+) as a tracked process "+'
                    + re.escape(WIN_EXE) + r'"+(?:\s|$)', re.I)


def game_history(text):
    runs = []
    for line in text.splitlines():
        match = LAUNCH.match(line)
        if match:
            runs.append([match[1], match[2], '未记录退出码'])
        if not runs:
            continue
        ended = re.match(r'\[([0-9: -]+)\] AppID 1158850 no longer tracking PID (\d+), exit code (-?\d+)', line)
        if ended and ended[2] == runs[-1][1]:
            result = '正常退出' if ended[3] == '0' else '非正常退出'
            runs[-1][2] = f'{ended[1]}  {result}（退出码 {ended[3]}）'
    return runs
