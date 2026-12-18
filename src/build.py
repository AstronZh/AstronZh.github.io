# -*- coding: utf-8 -*-
"""Build single-file HTML: inject base64 card images (Lenormand + Tarot) into template."""
import base64
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))

SLUGS = [
    (1, "o-cavaleiro"), (2, "o-trevo"), (3, "o-navio"), (4, "a-casa"),
    (5, "a-arvore"), (6, "as-nuvens"), (7, "a-serpente"), (8, "o-caixao"),
    (9, "o-buque"), (10, "a-foice"), (11, "o-chicote"), (12, "os-passaros"),
    (13, "a-crianca"), (14, "a-raposa"), (15, "o-urso"), (16, "a-estrela"),
    (17, "a-cegonha"), (18, "o-cachorro"), (19, "a-torre"), (20, "o-jardim"),
    (21, "a-montanha"), (22, "os-caminhos"), (23, "o-rato"), (24, "o-coracao"),
    (25, "o-anel"), (26, "os-livros"), (27, "a-carta"), (28, "o-cigano"),
    (29, "a-cigana"), (30, "os-lirios"), (31, "o-sol"), (32, "a-lua"),
    (33, "a-chave"), (34, "os-peixes"), (35, "a-ancora"), (36, "a-cruz"),
]


def b64(path, mime):
    with open(path, "rb") as f:
        return "data:" + mime + ";base64," + base64.b64encode(f.read()).decode("ascii")


def main():
    imgs = {}
    for n, slug in SLUGS:
        imgs[str(n)] = b64(os.path.join(BASE, "cards", slug + ".webp"), "image/webp")

    tarot = {}
    tarot_dir = os.path.join(BASE, "tarot_cards")
    for f in sorted(os.listdir(tarot_dir)):
        if f.lower().endswith(".jpg"):
            tarot[f] = b64(os.path.join(tarot_dir, f), "image/jpeg")

    with open(os.path.join(BASE, "template.html"), encoding="utf-8") as f:
        tpl = f.read()

    with open(os.path.join(BASE, "pair_meanings.json"), encoding="utf-8") as f:
        pairs = json.load(f)

    for ph in ("__CARDS_JSON__", "__TAROT_JSON__", "__PAIR_JSON__"):
        if ph not in tpl:
            print("ERROR: placeholder", ph, "not found")
            sys.exit(1)

    out = tpl.replace("__CARDS_JSON__", json.dumps(imgs))
    out = out.replace("__TAROT_JSON__", json.dumps(tarot))
    out = out.replace("__PAIR_JSON__", json.dumps(pairs, ensure_ascii=False))

    # 输出到仓库根目录的 index.html（GitHub Pages 入口）
    out_path = os.path.join(BASE, "..", "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out)

    print("OK -> %s (%.2f MB, %d lenormand + %d tarot images, %d pair meanings)" % (
        out_path, os.path.getsize(out_path) / 1024 / 1024, len(imgs), len(tarot), len(pairs)))


if __name__ == "__main__":
    main()
