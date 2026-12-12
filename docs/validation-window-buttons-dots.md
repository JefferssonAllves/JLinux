# Botões de janela somente com bolinhas

Aplicado em 12/12/2026 ao Hyprland ativo. Configuração hyprbars em ~/.config/hypr/hyprland.lua: icon_on_hover=false e ícones vazios nos três botões. Tamanhos, cores e callbacks de minimizar/maximizar/fechar preservados. Backup em ~/.config/hypr/hyprland.before-dots-20261212-104634.lua.

hyprctl reload config-only passou; configerrors vazio. Validação visual no monitor físico: cursor movido sobre cada um dos três botões de uma janela Foot e três capturas recortadas da decoração inspecionadas; nenhum símbolo aparece. Não houve cliques nos botões nem encerramento de apps. Patch reproduzível em config/hypr/rose-glass/window-buttons-dots.patch.

Aplica-se às decorações hyprbars do desktop atual. Cabeçalhos próprios desenhados por aplicativos não são modificados por esta configuração.
