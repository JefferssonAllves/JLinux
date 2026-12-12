# Português do Brasil no desktop

Aplicado em 12/12/2026. /etc/locale.conf já define LANG=pt_BR.UTF-8 e locale -a confirmou pt_BR.utf8 instalado. A sessão Hyprland/Waybar não tinha LANG/LANGUAGE/LC_MESSAGES herdados; configuração do compositor passou a fornecer LANG, LANGUAGE=pt_BR:pt, LC_MESSAGES e LC_TIME para os apps.

Persistido em ~/.config/hypr/hyprland.lua e ~/.config/environment.d/10-jlinux-language.conf. Também aplicado ao compositor ativo por hl.env e aos serviços ativados via D-Bus/systemd. Backup do arquivo anterior em ~/.local/state/jlinux/locale-backup-20261212-104427/. Não alterado teclado, LC_ALL ou nomes de pastas pessoais.

Verificação: processo locale iniciado pelo próprio Hyprland (hl.exec_cmd) confirmou pt_BR.UTF-8 em todas as categorias, sem LC_ALL forçado. Calendário iniciado pelo desktop mostrou dezembro e dias dom/seg/ter/qua/qui/sex/sáb; captura recortada do monitor físico inspecionada e popup fechado com Escape. Nenhum aplicativo pessoal reiniciado ou sessão encerrada.

Aplicativos já abertos podem precisar reabrir para herdar o idioma. Aplicativos sem tradução pt_BR podem manter trechos em outro idioma. Não foi realizada revisão visual de todos os aplicativos instalados.
