# Cenas Manim — pepper.dev.br

Fonte da verdade dos códigos das cenas Manim usadas nos posts do site.
A biblioteca do banco (`manim_scenes`) é só cache de render: se o banco
for resetado, as cenas são re-renderizadas a partir daqui.

## Convenção

- Uma pasta por tema: `<tema>/<nome-da-cena>.py`
- Cada arquivo define uma única subclasse de `Scene`
- O nome do arquivo em kebab-case vira o `name` na biblioteca do site
- Renderizar via MCP do site (`render_manim_animation`) passando o
  conteúdo do arquivo em `sceneCode` e a classe em `sceneClassName`

## Histórico

As cenas anteriores a dez/2026 viviam só no banco do servidor antigo e
foram perdidas na migração para o Railway. Este repositório existe para
isso não acontecer de novo.
