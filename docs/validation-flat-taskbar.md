# Barra sem cards e calendário funcional

Aplicado em 12/12/2026 à configuração ativa ~/.config/hypr/rose-glass. Backup dos três arquivos em before-flat-20261212-103900. Patches reproduzíveis nesta branch: config/hypr/rose-glass/{waybar.css,waybar.json,calendar-popup.py}.patch.

Fundos, bordas, raios e sombras removidos do relógio e grupo de controles da direita, inclusive hover. Feedback por cor/texto preserva áreas clicáveis. Calendário usa Wayland explicitamente, camada overlay e âncora esquerda acima da barra inferior. Causa da janela invisível: Gtk.Revealer aguardava map para revelar o filho, impedindo a apresentação inicial; set_reveal_child(True) agora ocorre antes de show_all.

Validação na sessão real Hyprland: captura da barra 1600x48 inspecionada antes/depois; clique de mouse virtual real no relógio abriu calendário visível à esquerda, confirmado por hyprctl layers e captura recortada inspecionada. Escape fecha. Capturas limitadas à barra/calendário; arquivos de captura não versionados. Nenhum logout, reinício de compositor ou alteração de volume/rede. Waybar recarregado por SIGUSR2. JSON e sintaxe Python conferidos, diff --check passou.

Não testadas ações de rede/áudio, pois o pedido alterou o estilo desses botões e não seus comandos. Política futura: verificar visualmente a interface ativa e interações alteradas antes de afirmar conclusão; se captura indisponível, declarar o limite.
