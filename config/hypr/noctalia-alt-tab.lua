-- Install wrapper in ~/.local/bin; replace existing Alt+Tab bindings.
hl.bind("ALT + Tab", hl.dsp.exec_cmd("~/.local/bin/noctalia-window-switcher hold all"))
hl.bind("ALT + SHIFT + Tab", hl.dsp.exec_cmd("~/.local/bin/noctalia-window-switcher hold all reverse"))
