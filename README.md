# Cartões Comemorativos Online

Página simples para gerar cartões comemorativos personalizados: digite o nome da pessoa, o cartão se monta na hora e o botão de compartilhar abre a folha de compartilhamento do celular já com a imagem pronta para enviar no WhatsApp.

## Como usar

- **Online (GitHub Pages):** abra o `index.html` publicado, digite o nome e toque em **Compartilhar no WhatsApp**. Também há botão para apenas baixar a imagem.
- **Local, em lote:** `python3 gerar_cartao.py "João" "Ana Paula"` gera um PNG por nome (requer Pillow e a ilustração base na mesma pasta).

O `index.html` é autossuficiente: a ilustração do cartão vai embutida no próprio arquivo, sem dependências externas.
