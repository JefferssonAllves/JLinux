# Ajustes rápidos simplificados

Aplicado em 12/12/2026 ao Hyprland/Waybar ativo, mantendo Noctalia 5.7.0. Backup em ~/.local/state/jlinux/quick-controls-backup-20261212-105331/.

Noctalia: centro sem sidebar, largura reduzida, só atalhos Wi-Fi/Bluetooth/sessão, sem visualizador ou cartão de eventos; launcher compacto e configurações avançadas ocultas. Tema escuro/glass do wallpaper preservado. Configuração validada pelo CLI e recarregada sem reiniciar processo.

A engrenagem do Waybar agora abre o painel GTK rápido existente, simplificado para Wi-Fi/Bluetooth, seletores de redes/dispositivos, sliders de volume/brilho e desligar/reiniciar/sair com confirmação. Sem modo avião conforme pedido posterior. Esse painel é complementar, não uma nova interface nativa interna do Noctalia. Removeu o mixer extra e corrigiu o mesmo bloqueio de Gtk.Revealer da versão antiga. Popover overlay acima da barra. Só a engrenagem é mostrada; rótulo Controles removido. Módulo pulseaudio/slider permite ajustar som na barra, sem abrir painel. Clique no ícone de áudio alterna mudo; scroll continua ajustando volume.

Validação real: clique na engrenagem abriu rose-quick-controls e captura recortada foi inspecionada. Barra com slider/engrenagem inspecionada. Clique real no slider alterou volume de 78% para 33%, restaurado a 78% após teste. Teste GTK com comandos simulados abriu e cancelou confirmações dos três botões de energia; nenhuma ação de energia/rede foi executada. Python AST, JSON, Noctalia config validate e git diff --check passaram.

Brilho: não há dispositivo em /sys/class/backlight no monitor externo. ddcutil instalado e i2c-dev carregado para consulta somente de leitura; detect identificou Samsung S20B300 em HDMI-A-1 como Invalid display e getvcp 10 falhou, inclusive como root. Slider de brilho permanece desativado com Indisponível, sem fingir ajuste. Nenhuma permissão ampla, regra sudo ou grupo de usuário alterado. Suporte depende do monitor/DDC-CI.

Não foram testados desligamento/reboot/logout reais nem conexão/desconexão de rede/Bluetooth para preservar trabalho e acesso remoto. Sem benchmark de desempenho; não foram ativados serviços decorativos extras ou alterados wallpapers/sessão.
