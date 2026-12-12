import os
import sys
import subprocess

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
gi.require_version("GtkLayerShell", "0.1")
from gi.repository import Gdk, GLib, Gtk, GtkLayerShell


STYLE = b"""
window { background: transparent; }
#controls {
    padding: 16px;
    border-radius: 20px;
    border: 1px solid #826078;
    background-image: linear-gradient(125deg, rgba(49,31,53,.97), rgba(28,20,36,.98));
    color: #fffafd;
    font-family: "Adwaita Sans", sans-serif;
    font-size: 14px;
}
#controls .title { font-size: 20px; font-weight: 700; }
#controls .muted { color: #dec2df; font-size: 12px; }
#controls .card { padding: 8px 12px; background: #302639; border-radius: 12px; }
#controls button {
    color: #fffafd;
    background: #392c43;
    border: 1px solid transparent;
    border-radius: 12px;
    min-height: 34px;
    box-shadow: none;
    text-shadow: none;
}
#controls button:hover { background: #59405e; }
#controls button:checked { color: #2b1b35; background: #ffd2eb; }
#controls button:disabled { color: #cfb2cf; background: #302639; }
#controls button:focus, #controls scale:focus { border-color: #ffd2eb; }
#controls scale trough { background: #2b1b35; border-color: transparent; }
#controls scale highlight { background: #f3abd9; border-color: transparent; }
#controls scale slider { background: #fff1fa; border-color: #f3abd9; }
"""


def command(*args):
    try:
        result = subprocess.run(
            args, capture_output=True, text=True, timeout=2,
            env={**os.environ, "LC_ALL": "C"},
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None


def audio_state(output):
    fields = (output or "").split()
    if len(fields) >= 2 and fields[0] == "Volume:":
        return round(float(fields[1]) * 100), "[MUTED]" in fields
    return None, False


def brightness_state(output):
    fields = (output or "").split(",")
    if len(fields) == 5 and fields[1] == "backlight":
        return int(fields[3].rstrip("%"))
    return None


SECTION = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("audio", "network") else "all"

def activate(app):
    if window := next(iter(app.get_windows()), None):
        window.destroy()
        return

    window = Gtk.ApplicationWindow(application=app, title="Ajustes rápidos")
    window.set_decorated(False)
    window.set_default_size(340, -1)
    GtkLayerShell.init_for_window(window)
    GtkLayerShell.set_namespace(window, "rose-quick-controls")
    GtkLayerShell.set_layer(window, GtkLayerShell.Layer.OVERLAY)
    GtkLayerShell.set_keyboard_mode(window, GtkLayerShell.KeyboardMode.ON_DEMAND)
    right_margin, bottom_margin = 12, 2
    for edge in (GtkLayerShell.Edge.BOTTOM, GtkLayerShell.Edge.RIGHT):
        GtkLayerShell.set_anchor(window, edge, True)
        GtkLayerShell.set_margin(window, edge, bottom_margin if edge == GtkLayerShell.Edge.BOTTOM else right_margin)

    screen = window.get_screen()
    if visual := screen.get_rgba_visual():
        window.set_visual(visual)
    style = Gtk.CssProvider()
    simple_style = b"""
#controls { padding: 12px; border-radius: 10px; background-image: none; background-color: #211727; }
#controls .title { font-size: 14px; font-weight: 600; }
#controls .card { padding: 0; background: transparent; }
#controls button { border-radius: 6px; min-height: 26px; background: transparent; }
#controls button:hover { background: #392c43; }
#controls button:checked { background: #49334e; color: #f3abd9; }
#controls button:disabled { background: transparent; color: #dec2df; }
""" if SECTION != "all" else b""
    style.load_from_data(STYLE + simple_style)
    Gtk.StyleContext.add_provider_for_screen(screen, style, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

    panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12, name="controls")
    status = Gtk.Label(xalign=0, wrap=True)
    status.set_no_show_all(True)

    def report(message):
        status.set_text(message)
        status.set_visible(bool(message))

    def open_manager(*args):
        try:
            subprocess.Popen(args)
        except OSError:
            report("Não foi possível abrir o gerenciador.")
        else:
            window.destroy()

    def icon_button(icon, name):
        button = Gtk.Button.new_from_icon_name(icon, Gtk.IconSize.BUTTON)
        button.set_tooltip_text(name)
        button.get_accessible().set_name(name)
        return button

    header = Gtk.Box(spacing=8)
    title = Gtk.Label(label={"audio":"Som", "network":"Wi-Fi", "all":"Ajustes rápidos"}[SECTION], xalign=0)
    title.get_style_context().add_class("title")
    header.pack_start(title, True, True, 0)
    close = icon_button("window-close-symbolic", "Fechar (Esc)")
    close.connect("clicked", lambda _: window.destroy())
    if SECTION == "all":
        header.pack_end(close, False, False, 0)
    panel.add(header)

    def toggle(label, active, update):
        button = Gtk.ToggleButton(label=label)
        button.set_active(bool(active))
        button.set_sensitive(active is not None)
        button.get_accessible().set_name(label)
        button.set_label(label + (" · indisponível" if active is None else ""))

        def change(widget):
            enabled = widget.get_active()
            if update(enabled) is None:
                widget.handler_block(handler)
                widget.set_active(not enabled)
                widget.handler_unblock(handler)
                report(f"Não foi possível alterar {label.lower()}.")
            else:
                report("")

        handler = button.connect("toggled", change)
        return button

    links = Gtk.Box(spacing=8, homogeneous=True)
    wifi = command("nmcli", "radio", "wifi") if SECTION != "audio" else None
    bluetooth = (command("bluetoothctl", "show") or "") if SECTION == "all" else ""
    for label, active, update, manager, manager_args in (
        ("Wi-Fi", wifi == "enabled" if wifi in ("enabled", "disabled") else None,
         lambda on: command("nmcli", "radio", "wifi", "on" if on else "off"),
         "Redes…", ("foot", "--title=Conexões de rede", "nmtui")),
        ("Bluetooth", "Powered: yes" in bluetooth if "Powered:" in bluetooth else None,
         lambda on: command("bluetoothctl", "power", "on" if on else "off"),
         "Dispositivos…", ("blueman-manager",)),
    ):
        if SECTION == "audio" or (SECTION == "network" and label != "Wi-Fi"):
            continue
        column = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL if SECTION == "network" else Gtk.Orientation.VERTICAL, spacing=8)
        column.add(toggle(label, active, update))
        button = Gtk.Button(label=manager)
        button.connect("clicked", lambda _, args=manager_args: open_manager(*args))
        column.add(button)
        links.add(column)
    if SECTION != "audio":
        panel.add(links)
    if SECTION == "network":
        networks = command("nmcli", "--terse", "--escape", "no", "-f", "IN-USE,SIGNAL,SECURITY,SSID", "device", "wifi", "list", "--rescan", "no")
        listing = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        seen = set()
        for line in (networks or "").splitlines():
            fields = line.split(":", 3)
            if len(fields) != 4 or not fields[3] or fields[3] in seen:
                continue
            active, strength, security, ssid = fields
            seen.add(ssid)
            button = Gtk.Button(label=("✓ " if active == "*" else "") + ssid + " · " + strength + "%")
            button.set_tooltip_text("Rede conectada" if active == "*" else "Conectar · autenticação em janela separada" )
            button.set_sensitive(active != "*")
            button.connect("clicked", lambda _, name=ssid: open_manager("foot", "--title=Conectar ao Wi-Fi", "nmcli", "--ask", "device", "wifi", "connect", name))
            listing.add(button)
        if not seen:
            listing.add(Gtk.Label(label="Nenhuma rede disponível."))
        scroll = Gtk.ScrolledWindow()
        scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        scroll.set_min_content_height(120)
        scroll.set_max_content_height(250)
        scroll.set_propagate_natural_height(True)
        scroll.add(listing)
        panel.add(scroll)

    def slider(label, icon, value, minimum, update, action=None):
        card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        card.get_style_context().add_class("card")
        row = Gtk.Box(spacing=8)
        row.add(Gtk.Image.new_from_icon_name(icon, Gtk.IconSize.MENU))
        row.pack_start(Gtk.Label(label=label, xalign=0), True, True, 0)
        level = Gtk.Label(label="Indisponível" if value is None else f"{value}%")
        level.get_style_context().add_class("muted")
        row.add(level)
        if action is not None:
            row.add(action)
        card.add(row)
        scale = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, minimum, 100, 1)
        scale.set_draw_value(False)
        scale.get_accessible().set_name(label)
        scale.set_sensitive(value is not None)
        pending = 0
        if value is not None:
            scale.set_value(value)

        def apply():
            nonlocal pending
            pending = 0
            if update(round(scale.get_value())) is None:
                report(f"Não foi possível ajustar {label.lower()}.")
            else:
                report("")
            return GLib.SOURCE_REMOVE

        def change(widget):
            nonlocal pending
            level.set_text(f"{widget.get_value():.0f}%")
            if pending:
                GLib.source_remove(pending)
            pending = GLib.timeout_add(100, apply)

        def finish(_):
            if pending:
                GLib.source_remove(pending)
                apply()

        scale.connect("value-changed", change)
        window.connect("destroy", finish)
        card.add(scale)
        panel.add(card)

    if SECTION != "network":
        sink = "@DEFAULT_AUDIO_SINK@"
        volume, muted = audio_state(command("wpctl", "get-volume", sink))
        slider("Volume", "audio-volume-high-symbolic", volume, 0,
               lambda value: command("wpctl", "set-volume", sink, f"{value}%"),
               toggle("Mudo", muted if volume is not None else None,
                      lambda on: command("wpctl", "set-mute", sink, str(int(on)))))
    if SECTION == "all":
        backlight = ("brightnessctl", "--class=backlight")
        slider("Brilho", "display-brightness-symbolic",
               brightness_state(command(*backlight, "--machine-readable", "info")), 2,
               lambda value: command(*backlight, "set", f"{value}%"))

    power = Gtk.Box(spacing=6, homogeneous=True)
    actions = {
        "Desligar": ("systemctl", "poweroff"),
        "Reiniciar": ("systemctl", "reboot"),
        "Sair": ("hyprctl", "dispatch", "hl.dsp.exit()"),
    }
    confirming_power = False

    def confirm_power(_, name):
        nonlocal confirming_power
        confirming_power = True
        dialog = Gtk.MessageDialog(transient_for=window, modal=True,
            message_type=Gtk.MessageType.QUESTION, buttons=Gtk.ButtonsType.NONE,
            text=name + " o computador?" if name != "Sair" else "Sair da sessão?")
        dialog.format_secondary_text("Salve seus arquivos antes de continuar.")
        dialog.add_buttons("Cancelar", Gtk.ResponseType.CANCEL, "Confirmar", Gtk.ResponseType.OK)
        response = dialog.run()
        dialog.destroy()
        confirming_power = False
        if response == Gtk.ResponseType.OK:
            if command(*actions[name]) is None:
                report("Não foi possível concluir a ação.")
    for name in actions:
        button = Gtk.Button(label=name)
        button.connect("clicked", confirm_power, name)
        power.add(button)
    if SECTION == "all":
        panel.add(power)
    panel.add(status)

    def escape(_, event):
        if event.keyval == Gdk.KEY_Escape:
            window.destroy()
            return True
        return False

    def dismiss_on_focus_loss(window, _event):
        if not confirming_power:
            window.destroy()
        return False

    window.connect("focus-out-event", dismiss_on_focus_loss)
    window.connect("key-press-event", escape)
    reveal = Gtk.Revealer(transition_type=Gtk.RevealerTransitionType.SLIDE_UP, transition_duration=180)
    reveal.add(panel)
    window.add(reveal)
    reveal.set_reveal_child(True)
    window.show_all()


if __name__ == "__main__":
    app = Gtk.Application(application_id="org.jlinux.RoseQuickControls." + SECTION)
    app.connect("activate", activate)
    raise SystemExit(app.run([]))
