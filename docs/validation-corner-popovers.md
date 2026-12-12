# Painéis simples no canto direito

Aplicado na sessão Hyprland em 12/12/2026. Os cliques de som e Wi-Fi do Waybar usam o painel GTK já existente em modos separados; a engrenagem preserva os ajustes completos. Todos ficam à direita, margem lateral de 12 px e distância de 2 px da área reservada pela barra. A posição independe do cursor.

Som: título compacto, volume e mudo, sem cartão interno nem botão de fechar. Wi-Fi: ativação, gerenciador e lista rolável de redes, sem cartões. Esc e perda de foco fecham os painéis. Paleta roxa/rosada preservada, fundo sólido nos modos simples. O Noctalia recebe a mesma paleta personalizada (incluindo as cores de terminal obrigatórias).

Instalação: copiar quick-controls.py para ~/.config/hypr/rose-glass/; aplicar corner-popovers.patch ao Waybar após focused-popovers.patch; copiar config/noctalia/rose-glass.toml e palettes/JLinuxRose.json para ~/.config/noctalia/. Recarregar Waybar com SIGUSR2. Aplicado sem encerrar a sessão. Backups em ~/.local/state/jlinux/anchored-panels-20261212-110244/ e simple-corner-panels-*.

Validação: sintaxe Python, JSON, TOML e git diff --check. Teste GTK tests/hypr/quick-controls.py em modos all/audio/network: confirmações de energia canceladas; isolamento dos controles e SSID com dois-pontos verificados com backend simulado. Cliques reais nos três ícones e capturas recortadas do monitor 1600×900 conferidos; borda direita x=1588 e base y=850, acima da barra y=852. Painéis de som 213×130, Wi-Fi 248×224; a lista pode rolar conforme a quantidade de redes.

Não houve teste de conexão com outra rede nem execução das ações de energia. Autenticação de uma nova rede continua pelo nmcli --ask em terminal separado. Brilho permanece indisponível neste monitor externo. Isso personaliza o shell provisório Hyprland, sem alteração no compositor nativo C.
