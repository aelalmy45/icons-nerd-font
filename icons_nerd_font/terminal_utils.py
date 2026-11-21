import shutil as terminal
import subprocess as sp


def get_terminal_size():
    size = terminal.get_terminal_size()
    return size.columns, size.lines


def get_page_size():
    _, height = get_terminal_size()
    page_size = height - 7  # search, status, help, footer etc.
    return max(page_size, 1)


def clear_screen():
    sp.run("clear", shell=True, check=False)


def format_result(glyph, selected=False):
    marker = "> " if selected else "  "
    return f"{marker}{glyph.character}  {glyph.unicode:<8}  {glyph.name}"
