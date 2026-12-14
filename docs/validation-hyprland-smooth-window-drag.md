# Arraste de janela no Hyprland com Winsnap

O daemon mantém o tamanho durante o arraste e deixa o compositor mover a janela. A correção para manter a barra de título acessível roda na soltura. A prévia e o encaixe do Winsnap continuam ativos. No Hyprland, a margem magnética do monitor fica em zero e a atração entre janelas continua ativa.

O patch `winsnap-smooth-drag.patch` contém a configuração completa do Winsnap desta sessão sobre o upstream `efbd077f27d76897f0653150bf83bc15987d561c`. Aplique com `git apply --unidiff-zero` nesse checkout e compile o alvo `winsnap`. O patch `smooth-window-drag.patch` remove o temporizador do perfil Hyprland que já usa o Winsnap, e deve ser aplicado junto do daemon atualizado. A instalação ativa mantém cópias do binário, do patch anterior e da configuração em `~/.local/state/winsnap/before-smooth-drag/`.

No monitor 1600×900, cliques e arrastes de janelas temporárias exercitaram prévia no topo e nas laterais, maximização, encaixe em ambas as metades e soltura livre. Durante o arraste a janela manteve 700×500. No topo o cliente acompanhou o cursor até y=37. Na soltura livre, o cliente foi de y=77 a y=85, mantendo a barra acessível. Os testes do Winsnap também passaram. Não houve medição de tempo de quadro ou teste em vários monitores.
