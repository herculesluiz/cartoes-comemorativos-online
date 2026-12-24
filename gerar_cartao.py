#!/usr/bin/env python3
"""
Gera cartões de Natal pessoais personalizados sobre a ilustração base.

Uso:
    python3 gerar_cartao.py "Maria Clara"
    python3 gerar_cartao.py "João" "Ana Paula" "Tia Rosa"

Cada nome gera um arquivo cartao_<nome>.png nesta mesma pasta.
Sem nenhum nome, gera só o cartão base (cartao_base.png).
"""
import glob
import os
import re
import sys
import unicodedata

from PIL import Image, ImageDraw, ImageFont

PASTA = os.path.dirname(os.path.abspath(__file__))
FONTES = "/usr/share/fonts/truetype/noto"
SERIF_BOLD = f"{FONTES}/NotoSerifDisplay-Bold.ttf"
SERIF_IT = f"{FONTES}/NotoSerifDisplay-Italic.ttf"
SERIF = f"{FONTES}/NotoSerif-Regular.ttf"

VERDE = (38, 74, 52)
VINHO = (146, 32, 40)
TEXTO = (74, 72, 60)

# área livre da ilustração (centro deslocado para a direita)
CENTRO_X = 705
LARGURA_MAX = 680


def fonte(caminho, tamanho):
    return ImageFont.truetype(caminho, tamanho)


def centralizado(draw, y, texto, fnt, cor):
    largura = draw.textlength(texto, font=fnt)
    draw.text((CENTRO_X - largura / 2, y), texto, font=fnt, fill=cor)


def carregar_fundo():
    preferido = os.path.join(PASTA, "fundo_presepio.webp")
    candidatos = [preferido] if os.path.exists(preferido) else sorted(glob.glob(os.path.join(PASTA, "media-generation-*.webp")))
    if not candidatos:
        raise SystemExit("Ilustração base não encontrada nesta pasta.")
    img = Image.open(candidatos[-1]).convert("RGB")
    return img.resize((1080, 1350), Image.LANCZOS)


def desenhar_base():
    img = carregar_fundo()
    draw = ImageDraw.Draw(img)
    centralizado(draw, 170, "Feliz Natal", fonte(SERIF_BOLD, 104), VERDE)
    # divisor simples
    y = 330
    draw.line([(CENTRO_X - 150, y), (CENTRO_X - 26, y)], fill=VINHO, width=3)
    draw.line([(CENTRO_X + 26, y), (CENTRO_X + 150, y)], fill=VINHO, width=3)
    draw.ellipse([CENTRO_X - 8, y - 8, CENTRO_X + 8, y + 8], fill=VINHO)

    mensagem = [
        "Que o nascimento de Jesus",
        "renove a fé e a esperança",
        "no seu coração, e traga paz",
        "para você e sua família.",
        "",
        "Que 2027 venha com muitas",
        "conquistas e motivos",
        "para sorrir!",
    ]
    y = 585
    for linha in mensagem:
        if linha:
            centralizado(draw, y, linha, fonte(SERIF, 36), TEXTO)
        y += 52

    assinatura = "Com carinho, Hércules"
    f_ass = fonte(SERIF_IT, 44)
    draw.text((770 - draw.textlength(assinatura, font=f_ass) / 2, 1010), assinatura, font=f_ass, fill=VINHO)
    return img


def aplicar_nome(img, nome):
    img = img.copy()
    draw = ImageDraw.Draw(img)
    texto = f"{nome},"
    tamanho = 88
    while tamanho > 38 and draw.textlength(texto, font=fonte(SERIF_IT, tamanho)) > LARGURA_MAX:
        tamanho -= 4
    centralizado(draw, 415, texto, fonte(SERIF_IT, tamanho), VINHO)
    return img


def slug(nome):
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "_", nome).strip("_").lower()


def main():
    base = desenhar_base()
    nomes = sys.argv[1:]
    if not nomes:
        caminho = os.path.join(PASTA, "cartao_base.png")
        base.save(caminho)
        print(f"Cartão base salvo: {caminho}")
        return
    for nome in nomes:
        caminho = os.path.join(PASTA, f"cartao_{slug(nome)}.png")
        aplicar_nome(base, nome).save(caminho)
        print(f"Cartão salvo: {caminho}")


if __name__ == "__main__":
    main()
