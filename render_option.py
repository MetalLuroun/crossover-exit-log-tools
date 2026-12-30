"""Pure byte-preserving transformer for TGAAC INI data."""
import re


def change_contents(data, desired):
    if desired not in (b'OFF', b'ON'):
        raise ValueError('未知的渲染选项。')
    section = None
    indices = []
    lines = data.splitlines(keepends=True)
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(b'['):
            section = stripped.upper()
        if section == b'[CPU]' and re.match(rb'(?i)RenderingThread\s*=', stripped):
            indices.append(i)
    if len(indices) != 1:
        raise ValueError('没有找到唯一的 RenderingThread 选项，保留当前文件。')
    i = indices[0]
    match = re.fullmatch(rb'(?i)(\s*RenderingThread[ \t]*=[ \t]*)(ON|OFF)([ \t]*)(\r?\n)?', lines[i])
    if not match:
        raise ValueError('现有配置格式已改变，保留当前文件。')
    lines[i] = lines[i][:match.start(2)] + desired + lines[i][match.end(2):]
    return b''.join(lines)
