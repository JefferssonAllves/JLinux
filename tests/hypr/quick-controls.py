"""Exercise panel confirmation/cancellation without running power or radio commands."""
import importlib.util
import sys
import gi
gi.require_version('Gtk','3.0')
from gi.repository import Gtk,GLib,Gio
spec=importlib.util.spec_from_file_location('quick',sys.argv[1]);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
module.SECTION = sys.argv[2] if len(sys.argv) > 2 else "all"
calls=[]
def command(*args):
    calls.append(args)
    if args[:2]==('wpctl','get-volume'):return 'Volume: 0.50'
    if args[:3]==('nmcli','radio','wifi'):return 'enabled'
    if args[:2]==('bluetoothctl','show'):return 'Powered: yes'
    if '--terse' in args:return '*:90:WPA2:Test:Network\n:70:WPA2:Other'
    return None
module.command=command
app=Gtk.Application(application_id='org.jlinux.QuickTest',flags=Gio.ApplicationFlags.NON_UNIQUE)
errors=[]
def children(widget):
    yield widget
    if isinstance(widget,Gtk.Container):
        for child in widget.get_children():yield from children(child)
def activate(app):
    module.activate(app)
    def test():
        try:
            window=app.get_active_window();assert window and window.get_visible()
            buttons={w.get_label():w for w in children(window) if isinstance(w,Gtk.Button)}
            def cancel():
                for top in Gtk.Window.list_toplevels():
                    if isinstance(top,Gtk.MessageDialog):top.response(Gtk.ResponseType.CANCEL)
                return False
            scales=[w for w in children(window) if isinstance(w,Gtk.Scale)]
            if module.SECTION == 'all':
                for label in ('Desligar','Reiniciar','Sair'):
                    GLib.timeout_add(100,cancel);buttons[label].clicked()
            else:
                assert not any(label in buttons for label in ('Desligar','Reiniciar','Sair','Dispositivos…'))
                assert len(scales) == (1 if module.SECTION == 'audio' else 0)
                if module.SECTION == 'network':
                    assert '✓ Test:Network · 90%' in buttons
                else:
                    assert not any(args[0] in ('nmcli','bluetoothctl') for args in calls)
            assert not any(args[0] in ('systemctl','hyprctl') for args in calls)
            assert 'Modo avião' not in buttons
            window.destroy()
        except BaseException as error:errors.append(error)
        app.quit();return False
    GLib.timeout_add(400,test)
app.connect('activate',activate);app.run([])
if errors:raise errors[0]
print('Quick panel:', module.SECTION, 'passed; no power/radio changes.')
