# Data e hora à esquerda da barra de tarefas

Aplicado em 12/12/2026 à sessão ativa Hyprland/Waybar. A configuração efetiva é ~/.config/hypr/rose-glass/waybar.json; modules-left passou de [] para ["clock"]. Módulo clock já existente preservado: hora e data em duas linhas, tooltip e calendário ao clicar. CSS, apps, tray e controles preservados. Backup: waybar.before-left-clock-20261212-103546.json, na mesma pasta.

Waybar PID 1783 recebeu SIGUSR2 e continuou ativo após recarregar. JSON validado. Não houve logout, reinício ou alteração do compositor. Reprodução da mudança em config/hypr/rose-glass/left-clock.patch.

Inicialmente foi preparada uma alteração na barra C do desktop antigo, baseada no pacote instalado; seus 54 testes passaram. Ao identificar que a sessão ativa agora usa Hyprland, essa alteração foi revertida e o pacote nativo NÃO foi instalado. A tentativa de instalação encontrou lock de outro pacman ativo; o lock e essa instalação concorrente foram preservados. Nenhum arquivo do pacote desktop foi alterado.

Não houve inspeção visual do monitor físico. A validação final limita-se à configuração e recarga do Waybar ativo.
