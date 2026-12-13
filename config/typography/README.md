# Tipografia JLinux Rose

Interface: Nunito SemiBold 11 (Google Fonts, SIL OFL), instalada em ~/.local/share/fonts/jlinux/Nunito.ttf com licença ao lado. GTK3/GTK4 e GNOME font-name usam Nunito SemiBold 11. Qt/KDE usam Nunito 11 peso 600 para fonte, menu e toolbar. Noctalia shell.font_family=Nunito, bar.main.font_weight=600. Hyprbars usa Nunito. Ícones de desktop Breeze; logos originais dos aplicativos preservadas. Textos normais Qt e Luciole brancos; cores semânticas e estados desativados preservados. Terminal/código mantêm FiraCode monoespaçada.

Aplicado em 13/12/2026; backup em ~/.local/state/jlinux-visual-backups/20261213-012641. Validados fontconfig, configurações GTK/Qt, configuração Noctalia e ausência de erros Hyprland. Captura inspecionada; não é auditoria de todos os aplicativos. Aplicativos podem exigir reabertura ou usar fontes próprias; páginas web preservam sua tipografia.

Alt+Tab no Hyprland: configuração local usa o seletor nativo Noctalia em modo hold/all; Alt+Shift+Tab usa reverse. Wrapper e exemplo em config/hypr/. Backup local hyprland.before-noctalia-alt-tab.lua. Recarregamento sem erros e IPC respondeu ok; sequência física de teclas ainda pendente de teste pelo usuário.
