# -*- coding: utf-8 -*-
"""
LoRA Librarian - Base Model Normalizer
Civitai gibi kaynaklardan gelen 'baseModel' etiketi çok sayıda küçük
varyasyonla gelebilir (ör. 'Flux.1 D', 'Flux.1 S', 'Flux.1 Krea').
Bu modül bu varyasyonları temiz, tutarlı klasör isimlerinde toplar ve
yeni/az bilinen teknolojileri (Krea, Anima, MOSS Image, Z-Image, Flux 2/3,
Chroma, HiDream, Qwen, Lumina, Wan, Hunyuan vb.) de tanır.

Sources like Civitai can return many small variations of the
'baseModel' tag (e.g. 'Flux.1 D', 'Flux.1 S', 'Flux.1 Krea'). This
module groups those variations into clean, consistent folder names and
also recognizes newer/less common technologies (Krea, Anima, Chroma,
HiDream, Qwen, Wan, Hunyuan etc.).
"""

import re

# Order matters: more specific patterns must come before broader ones.
# Sıra önemlidir: daha spesifik kalıplar daha genel olanlardan önce gelmeli.
_RULES = [
    (r"flux.*krea|krea.*flux", "Flux Krea"),
    # Separate ecosystems on Civitai: their LoRAs don't load into each other.
    (r"pony\s*v\s*7", "Pony V7"),
    (r"qwen\s*2\.1", "Qwen Image 2.1"),
    (r"qwen\s*2\b", "Qwen Image 2"),
    (r"qwen\s*3\b", "Qwen Image 3"),
    (r"wan\s*image", "Wan Image"),
    (r"happy\s*wan", "HappyWan"),
    (r"hunyuan\s*3d", "Hunyuan3D"),
    (r"hunyuan\s*1\b", "Hunyuan 1"),
    (r"fibo", "Fibo"),
    (r"ideogram", "Ideogram"),
    (r"ming\s*image", "Ming Image"),
    (r"\bsvd\b", "SVD"),
    # Flux generations are NOT cross-compatible, so they get separate folders.
    (r"flux[\s._\-]*3", "Flux 3"),
    (r"flux[\s._\-]*2", "Flux 2"),
    (r"flux", "Flux"),
    (r"moss", "MOSS Image"),
    (r"z[\s._\-]*image", "Z-Image"),
    (r"lumina", "Lumina"),
    (r"ernie", "Ernie Image"),
    (r"pix\s*art", "PixArt"),
    (r"\bkrea\b", "Krea"),
    (r"\banima\b|animagine", "Anima"),
    (r"chroma", "Chroma"),
    (r"hidream", "HiDream"),
    (r"qwen", "Qwen Image"),
    (r"\bwan\b|wan\s*video|wan\s*2", "Wan Video"),
    (r"hunyuan[\s._\-]*image", "Hunyuan Image"),
    (r"hunyuan", "Hunyuan Video"),
    (r"mochi", "Mochi"),
    (r"cogvideo", "CogVideoX"),
    (r"\bltx(?:v\d*)?\b", "LTX Video"),
    (r"cascade", "Stable Cascade"),
    (r"pony", "Pony"),
    (r"illustrious", "Illustrious"),
    (r"noobai", "NoobAI"),
    (r"sdxl|sd\s*xl", "SDXL"),
    (r"sd\s*3\.?5|stable\s*diffusion\s*3\.5", "SD 3.5"),
    (r"sd\s*3\b|stable\s*diffusion\s*3\b", "SD 3"),
    (r"sd\s*2|stable\s*diffusion\s*2", "SD 2.1"),
    (r"sd\s*1\.?5|stable\s*diffusion\s*1\.5", "SD 1.5"),
    (r"aura\s*flow", "AuraFlow"),
    (r"kolors", "Kolors"),
    (r"playground", "Playground"),
]

_COMPILED = [(re.compile(pat, re.IGNORECASE), name) for pat, name in _RULES]


def normalize_base_model(raw_name: str, unknown_label: str = "UnknownBase") -> str:
    """
    Map a raw baseModel string (possibly containing version/variation
    suffixes) to a clean canonical family name.

    Ham bir baseModel metnini (sürüm/varyasyon ekleri içerebilir) temiz
    ve kalıcı bir aile ismine dönüştürür.
    """
    if not raw_name:
        return unknown_label

    for pattern, canonical in _COMPILED:
        if pattern.search(raw_name):
            return canonical

    # Not in our known list: fall back to a lightly cleaned version of
    # whatever the source returned, so brand-new/unrecognized base
    # models still get their own sensible folder instead of being lost.
    cleaned = raw_name.strip()
    return cleaned if cleaned else unknown_label


# ---------------------------------------------------------------------------
# Base model hints written in the FILE NAME (fallback when Civitai gives none)
# Dosya adına yazılmış taban model ipuçları (Civitai verisi yoksa yedek)
# ---------------------------------------------------------------------------
_FN_TOKENS = [
    # (token regex on a lowercase token, canonical name, case_sensitive_original?)
    (re.compile(r"^(?:illust|illustrious|illustriousxl|ilxl)$"), "Illustrious", False),
    (re.compile(r"^(?:ill|illu|il|ixl)$"), "Illustrious", True),   # short forms only when UPPERCASE (ILL / IL) - 'ill health' is not a base model
    (re.compile(r"^(?:noob|noobai|noobaixl|nai)$"), "NoobAI", False),
    (re.compile(r"^(?:pony|ponyxl|pdxl|pony6|ponyv6|ponyv7)$"), "Pony", False),
    (re.compile(r"^(?:sdxl|sdxl10|sdxl1)$"), "SDXL", False),
    (re.compile(r"^(?:sd15|sd1\.5|sd1)$"), "SD 1.5", False),
    (re.compile(r"^flux\d*$"), "Flux", False),
]


def base_from_filename(filename: str) -> str:
    """Guess the base model from tags people put in file names
    ('Name_ILL_v2', 'Name [Pony]', 'Name-IL', 'NameIllustrious').
    Returns '' when there is no clear hint. Used only as a fallback,
    never to override Civitai's own data."""
    stem = filename.rsplit(".", 1)[0] if "." in filename else filename
    # split on separators and on camelCase / digit boundaries
    parts = re.split(r"[^A-Za-z0-9.]+", stem)
    tokens = []
    for p in parts:
        tokens.extend(re.findall(r"[A-Z]{2,}(?![a-z])|[A-Z][a-z]+|[a-z]+|\d+(?:\.\d+)?", p) or [p])
        tokens.append(p)
    found = []
    for tok in tokens:
        low = tok.lower()
        for rx, name, cs in _FN_TOKENS:
            if rx.match(low) and (not cs or tok.isupper()):
                if name not in found:
                    found.append(name)
    # an explicit family name ('Illustrious' ...) also counts when glued to other words
    low_stem = stem.lower()
    for word, name in (("illustrious", "Illustrious"), ("noobai", "NoobAI")):
        if word in low_stem and name not in found:
            found.append(name)
    return found[0] if len(found) == 1 else ""   # ambiguous ('Pony + ILL') -> no guess
