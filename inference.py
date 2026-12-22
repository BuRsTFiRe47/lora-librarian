# -*- coding: utf-8 -*-
"""
LoRA Librarian - inference helpers (UI-free, network-free).

TR: Model adı / sürüm adı / açıklama / örnek görsel promptları / dosyanın
    kendi içindeki (safetensors) eğitim bilgisinden çıkarım yapan saf fonksiyonlar.
EN: Pure functions that infer names, trigger words, recommended weight and a
    ready-to-use example prompt from the model title, version name, the
    (often very long) description, sample-image prompts and the metadata
    embedded in the .safetensors file itself.
"""
import html as _html
import json
import os
import re
import struct

# ---------------------------------------------------------------------------
# Embedded safetensors metadata (works even when Civitai knows nothing)
# ---------------------------------------------------------------------------
_MAX_HEADER = 32 * 1024 * 1024


def safetensors_ust_veri(path):
    """Return the `__metadata__` dict of a .safetensors file (header only,
    the weights are never read). {} for other formats / on any error."""
    if not str(path).lower().endswith(".safetensors"):
        return {}
    try:
        with open(path, "rb") as f:
            n = struct.unpack("<Q", f.read(8))[0]
            if n <= 0 or n > _MAX_HEADER:
                return {}
            hdr = json.loads(f.read(n).decode("utf-8", "ignore"))
        meta = hdr.get("__metadata__") or {}
        return {str(k): v for k, v in meta.items()} if isinstance(meta, dict) else {}
    except Exception:
        return {}


def yerel_isim(meta):
    """Best human-readable title stored by the trainer, or ''."""
    for key in ("modelspec.title", "ss_output_name", "modelspec.name"):
        v = str(meta.get(key) or "").strip()
        if v:
            return v
    return ""


def yerel_taban_model(meta):
    for key in ("ss_base_model_version", "modelspec.architecture", "ss_sd_model_name"):
        v = str(meta.get(key) or "").strip()
        if v:
            return v
    return ""


_GENEL_ETIKET = {
    "1girl", "1boy", "2girls", "2boys", "3girls", "solo", "multiple girls", "looking at viewer",
    "simple background", "white background", "grey background", "gray background", "black background",
    "blurry", "blush", "smile", "open mouth", "closed mouth", "standing", "sitting", "breasts",
    "medium breasts", "large breasts", "small breasts", "highres", "absurdres", "masterpiece",
    "best quality", "high quality", "realistic", "photorealistic", "full body", "upper body",
    "cowboy shot", "portrait", "close-up", "indoors", "outdoors", "nsfw", "sensitive", "general",
    "long hair", "short hair", "bangs", "hair between eyes", "jewelry", "thighs", "navel",
}
_SAC_GOZ = re.compile(r"^(?:black|blonde|blond|brown|red|white|silver|grey|gray|pink|blue|purple|violet|green|orange|multicolored|two-tone|dark|light)\s+(?:hair|eyes)$")


def yerel_trigger_adaylari(meta, en_cok=3):
    """Top training tags from `ss_tag_frequency`. For concept / character /
    outfit LoRAs the most frequent non-generic tag is almost always the
    trigger the author trained on."""
    raw = meta.get("ss_tag_frequency")
    if not raw:
        return []
    try:
        data = json.loads(raw) if isinstance(raw, str) else raw
    except Exception:
        return []
    sayac = {}
    for tags in (data or {}).values():
        if not isinstance(tags, dict):
            continue
        for tag, c in tags.items():
            tag = str(tag).strip()
            low = tag.lower().replace("_", " ")
            if not tag or low in _GENEL_ETIKET or _SAC_GOZ.match(low) or len(low) < 3:
                continue
            try:
                sayac[tag] = sayac.get(tag, 0) + int(c)
            except Exception:
                continue
    if not sayac:
        return []
    sirali = sorted(sayac.items(), key=lambda kv: -kv[1])
    zirve = sirali[0][1]
    secim = [k for k, c in sirali if c >= zirve * 0.8][:en_cok]
    return secim


# ---------------------------------------------------------------------------
# Title / version cleaning for better file names
# ---------------------------------------------------------------------------
_EMOJI = re.compile("[\U0001F000-\U0001FFFF←-⇿⌀-⏿☀-➿⬀-⯿️‍]")
_BASE_KELIME = (
    r"(?:illustrious(?:\s*xl)?|illustriousxl|il(?:xl)?|noob\s*ai(?:\s*xl)?|noobai(?:xl)?|pony(?:\s*(?:diffusion|xl|v?[67]))?|"
    r"krea(?:\s*\d)?|ltx\s*v?(?:\s*\d(?:\.\d)?)?|fibo(?:\s*2(?:\.0)?)?|hidream|moss\s*image|"
    r"pdxl|sdxl|sd\s*xl|sd\s*1\.?5|sd\s*2\.?1|sd3\.?5?|xl|flux(?:\.?\s*\d)?(?:\s*(?:dev|schnell|klein|krea))?|"
    r"z[\s\-]*image(?:\s*turbo)?|anima|chroma|qwen(?:\s*image)?|wan\s*\d*(?:\.\d+)?|hunyuan|lumina|auraflow|pixart)"
)
_PARANTEZ_BASE = re.compile(rf"(?i)\s*[\[\(\{{【（]\s*{_BASE_KELIME}(?:\s*[/&,+]\s*{_BASE_KELIME})*\s*[\]\)\}}】）]\s*")
_SONEK_BASE = re.compile(rf"(?i)\s*(?:[|/\-–—:]|\bfor\b|\bon\b)\s*{_BASE_KELIME}(?:\s*[/&,+]\s*{_BASE_KELIME})*\s*$")
_LORA_ETIKET = re.compile(r"(?i)(?:^|\s)[\[\(\{【]?\s*(?:lora|lycoris|locon|lokr|loha|dora)\s*[\]\)\}】]?(?=\s|$|[:|\-–—])")
_VERSIYON_RE = re.compile(r"(?i)^(?:v|ver\.?|version)?\s*(\d+(?:[._]\d+){0,2})\s*([a-z]?)$")


def temiz_model_adi(ad):
    """Strip decoration that makes file names noisy: emoji, '[Illustrious]'
    / '| Pony' base-model tags (the renamer adds the base model itself),
    stray 'LoRA' words, repeated separators. Never returns ''."""
    orijinal = (ad or "").strip()
    s = _EMOJI.sub("", orijinal)
    s = _html.unescape(s)
    s = _PARANTEZ_BASE.sub(" ", s)
    for _ in range(2):
        yeni = _SONEK_BASE.sub("", s)
        if yeni.strip():
            s = yeni
    yeni = _LORA_ETIKET.sub(" ", s)
    if re.search(r"[A-Za-zÀ-ɏЀ-ӿ぀-ヿ㐀-鿿]{2,}", yeni):
        s = yeni
    s = re.sub(r"\s*[|｜]\s*", " - ", s)
    s = re.sub(r"\s*[:：]\s*$", "", s)
    s = re.sub(r"\s{2,}", " ", s)
    s = re.sub(r"^[\s\-–—_.:,;|]+|[\s\-–—_.:,;|]+$", "", s)
    return s or orijinal or "_"


def surum_eki(surum_adi, model_adi):
    """Short suffix describing the VERSION so two versions of the same model
    stop colliding: ' v2.0' for numbered versions, ' (Lite)' for named ones,
    '' when the version adds nothing (it only repeats the title or the base
    model) or is too long to be a useful file-name part."""
    v = _EMOJI.sub("", surum_adi or "").strip()
    if not v:
        return ""
    v = _PARANTEZ_BASE.sub(" ", v)
    v = re.sub(rf"(?i)\b{_BASE_KELIME}\b", " ", v)
    v = _LORA_ETIKET.sub(" ", v)
    v = re.sub(r"[\[\]\(\)\{\}|]", " ", v)
    v = re.sub(r"\s{2,}", " ", v).strip(" -–—_.:,;")
    if not v:
        return ""
    m = _VERSIYON_RE.match(v)
    model_l = (model_adi or "").lower()
    if m:
        num = m.group(1).replace("_", ".")
        etiket = f"v{num}{m.group(2).lower()}"
        # title already ends with this version ("... v2", "... 2.0")
        if re.search(rf"(?i)(?:^|[\s_\-])v?{re.escape(num)}{re.escape(m.group(2))}\s*$", model_adi or ""):
            return ""
        return f" {etiket}"
    if v.lower() in model_l or model_l in v.lower() or len(v) > 24 or len(v.split()) > 3:
        return ""
    # "v2.0 Lite" -> keep as is
    m2 = re.match(r"(?i)^(?:v|ver\.?|version)?\s*(\d+(?:[._]\d+){0,2})\s+(.+)$", v)
    if m2:
        return f" v{m2.group(1).replace('_', '.')} ({m2.group(2).strip()})"
    return f" ({v})"


# ---------------------------------------------------------------------------
# Description analysis
# ---------------------------------------------------------------------------
_BLOK_AYIRAC = re.compile(r"(?i)</p>|<br\s*/?>|</li>|</div>|</h[1-6]>|</pre>|</tr>")
_ETIKET = re.compile(r"<[^>]+>")
_TRIGGER_CUE = re.compile(
    r"(?i)(?:trigger|activation|activate|key\s*word|tetikleyici|anahtar\s*kelime|触发|トリガー)"
)
# highlighted words that are never a trigger (settings, base models, scene/quality advice)
_TRIGGER_RED = re.compile(
    r"(?i)\b(?:background|backgrounds|lighting|light|quality|detail|detailed|weight|strength|prompt|negative|sampler|steps?|cfg|"
    r"clip|resolution|upscale|hires|version|epoch|checkpoint|model|recommended|illustrious|pony|noobai|sdxl|flux|anima|tag|tags)\b"
)
_ONEMLI_ETIKET = re.compile(r"(?is)<(code|kbd|mark|strong|b)\b[^>]*>(.*?)</\1>")
_YASAK_TRIGGER = {
    "trigger", "trigger word", "trigger words", "triggers", "activation", "keyword", "keywords", "note", "notes",
    "important", "tip", "tips", "recommended", "weight", "lora", "prompt", "prompts", "negative", "negative prompt",
    "example", "examples", "download", "version", "update", "none", "no trigger", "n/a", "na", "yes", "no", "and", "or",
}


def _blok_duz(htmlparca):
    return re.sub(r"\s+", " ", _html.unescape(_ETIKET.sub(" ", htmlparca))).strip()


def aciklama_duz_metin(h):
    """Plain text of a Civitai description with paragraph breaks kept."""
    if not h:
        return ""
    h = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</div>|</h[1-6]>|</pre>|</tr>", "\n", h)
    h = _ETIKET.sub(" ", h)
    h = _html.unescape(h)
    h = re.sub(r"[ \t ]+", " ", h)
    return re.sub(r"\n\s*\n+", "\n\n", h).strip()


def _gecerli_trigger_parca(p):
    p = p.strip().strip("\"'`“”‘’.:;!()[]")
    if not p or len(p) < 2 or len(p) > 60:
        return ""
    if p.lower() in _YASAK_TRIGGER:
        return ""
    if len(p.split()) > 6:
        return ""
    if re.fullmatch(r"[\d\s.,:/x×+\-–]+", p):  # weights, sizes, numbers
        return ""
    if re.search(r"(?i)^(?:https?://|www\.)|\.(?:com|net|org)\b|patreon|ko-?fi|discord", p):
        return ""
    if re.search(r"<lora:", p, re.I) or _TRIGGER_RED.search(p):
        return ""
    return p


def trigger_kod_etiketlerinden(h):
    """Highlighted words (<code>, <strong>, <b>, <mark> ...) in a paragraph
    that talks about triggers / keywords: authors almost always bold or
    code-format the actual trigger. Returns a list (may be empty)."""
    if not h:
        return []
    sonuc, gorulen = [], set()
    bloklar = _BLOK_AYIRAC.split(h)
    for i, blok in enumerate(bloklar):
        duz = _blok_duz(blok)
        if not duz or not _TRIGGER_CUE.search(duz):
            continue
        if re.search(r"(?i)negative", duz) and not re.search(r"(?i)trigger|activation", duz):
            continue
        # the highlighted words can sit in this block or in the next one
        # ("Trigger word:" <br> <code>foo</code>)
        adaylar = [blok]
        if len(duz) < 40 and i + 1 < len(bloklar):
            adaylar.append(bloklar[i + 1])
        for b in adaylar:
            for m in _ONEMLI_ETIKET.finditer(b):
                for parca in re.split(r"[,;/\n]", _blok_duz(m.group(2))):
                    p = _gecerli_trigger_parca(parca)
                    if p and p.lower() not in gorulen:
                        gorulen.add(p.lower())
                        sonuc.append(p)
    return sonuc[:8]


_AGIRLIK = re.compile(
    r"(?i)(?:weights?|strength|scale|lora\s*weight|ağırlık|güç|权重|重み|强度)\s*(?:of|is|at|around|about|between|:|=|-|–|~)*\s*"
    r"(\d(?:\.\d+)?)(?:\s*(?:-|–|—|to|~|/|and)\s*(\d(?:\.\d+)?))?"
)
_LORA_ETIKET_AGIRLIK = re.compile(r"<lora:[^:>]+:(-?\d(?:\.\d+)?)>")


def onerilen_agirlik(duz, ornek_promptlar=()):
    """(float or None). Recommended LoRA weight: 'weight 0.6-0.8' -> 0.7,
    '<lora:x:0.8>' in an example -> 0.8."""
    m = _AGIRLIK.search(duz or "")
    if m:
        try:
            a = float(m.group(1))
            b = float(m.group(2)) if m.group(2) else a
            if 0.05 <= a <= 2.0 and 0.05 <= b <= 2.0:
                return round((a + b) / 2, 2)
        except Exception:
            pass
    for p in list(ornek_promptlar) + [duz or ""]:
        m = _LORA_ETIKET_AGIRLIK.search(p or "")
        if m:
            try:
                w = float(m.group(1))
                if 0.05 <= w <= 2.0:
                    return w
            except Exception:
                pass
    return None


_ORNEK_CUE = re.compile(
    r"(?i)(?:example|sample|recommended|suggested|basic|simple|my|test|ornek|örnek)?\s*"
    r"(?:prompts?|promt|positive)\s*(?:example)?\s*[:：\-–]\s*"
)
_NEG_CUE = re.compile(r"(?i)negative\s*prompt|neg\s*prompt|negatif")


def _prompt_gibi_mi(s):
    parcalar = [p for p in s.split(",") if p.strip()]
    return len(parcalar) >= 3 and 20 <= len(s) <= 700


def aciklamadan_ornek_prompt(h):
    """Explicit example prompt written by the author: a 'Prompt: a, b, c'
    line or a <code>/<pre> block that reads like a comma-separated prompt.
    Negative prompts are skipped. Returns a list of candidates (best first)."""
    if not h:
        return []
    sonuc = []
    # 1) <pre>/<code> blocks
    for m in re.finditer(r"(?is)<(pre|code)\b[^>]*>(.*?)</\1>", h):
        s = _blok_duz(m.group(2))
        if _prompt_gibi_mi(s) and not _NEG_CUE.search(s[:20]):
            sonuc.append(s)
    # 2) 'Prompt:' lines
    duz = aciklama_duz_metin(h)
    for satir in duz.split("\n"):
        satir = satir.strip()
        if not satir or _NEG_CUE.search(satir[:40]):
            continue
        m = _ORNEK_CUE.search(satir)
        if m and m.start() < 25:
            s = satir[m.end():].strip()
            if _prompt_gibi_mi(s):
                sonuc.append(s)
    gorulen, temiz = set(), []
    for s in sonuc:
        k = s.lower()
        if k not in gorulen:
            gorulen.add(k)
            temiz.append(s)
    return temiz


def aciklama_ayarlari(duz):
    """cfg / sampler / steps / clip skip written in prose."""
    a = {}
    m = re.search(r"(?i)\bcfg(?:\s*scale)?\s*(?:of|:|=|at)?\s*(\d+(?:\.\d+)?)", duz or "")
    if m:
        a["cfg"] = m.group(1)
    m = re.search(r"(?i)\bsampler\s*(?:of|:|=)?\s*([A-Za-z][A-Za-z0-9+ ]{2,28}?)(?:[,;.\n]|$)", duz or "")
    if m:
        a["sampler"] = m.group(1).strip()
    m = re.search(r"(?i)\bsteps?\s*(?:of|:|=)?\s*(\d{1,3})\b", duz or "")
    if m:
        a["steps"] = m.group(1)
    m = re.search(r"(?i)\bclip\s*skip\s*(?:of|:|=)?\s*(\d)\b", duz or "")
    if m:
        a["clip_skip"] = m.group(1)
    return a


# ---------------------------------------------------------------------------
# Example prompt builder ("long description -> usable command")
# ---------------------------------------------------------------------------
_LORA_ICERIK = re.compile(r"<(?:lora|lyco|hypernet):[^>]*>", re.I)


def prompt_temizle(p, limit=420):
    p = _LORA_ICERIK.sub("", p or "")
    p = re.sub(r"\bBREAK\b", ",", p)
    p = re.sub(r"\s+", " ", p)
    p = re.sub(r"(?:\s*,\s*){2,}", ", ", p).strip(" ,")
    if len(p) > limit:
        kes = p[:limit].rsplit(",", 1)[0]
        p = kes.strip(" ,")
    return p


def en_iyi_ornek_gorsel(images, triggers, baslik_kelimeleri=()):
    """Pick the sample image whose prompt best demonstrates the LoRA:
    contains the triggers / title words, is reasonably short, is not
    a pure quality-tag dump. Returns the image's meta dict or None."""
    en_iyi, en_skor = None, -1
    trig = [t.lower() for t in triggers if t]
    for img in images or []:
        meta = img.get("meta") or {}
        p = meta.get("prompt") or ""
        if len(p) < 15:
            continue
        pl = _LORA_ICERIK.sub("", p).lower()
        skor = 3 * sum(1 for t in trig if t in pl)
        skor += sum(1 for w in baslik_kelimeleri if w in pl)
        parcalar = [x for x in pl.split(",") if x.strip()]
        if 6 <= len(parcalar) <= 40:
            skor += 2
        if len(pl) > 700:
            skor -= 3
        if skor > en_skor:
            en_iyi, en_skor = meta, skor
    return en_iyi


def ornek_prompt_olustur(lora_adi, triggers, h, images=None, baslik_kelimeleri=(), varsayilan_agirlik=0.8, ornek_filtre=None):
    """Turn a (long) description + sample images into ONE compact example.

    Returns dict(text=str, agirlik=float|None) or None when nothing useful
    can be built. `text` looks like:

        <lora:NAME:0.8>, trigger, subject, scene...
        Negative: ...
        Settings: CFG 6 · Euler a · 28 steps · Clip skip 2
    """
    duz = aciklama_duz_metin(h)
    ornekler = aciklamadan_ornek_prompt(h)
    agirlik = onerilen_agirlik(duz, ornekler)
    ayar = aciklama_ayarlari(duz)
    meta = en_iyi_ornek_gorsel(images, triggers, baslik_kelimeleri)

    govde = ""
    if ornekler:
        trig_l = [t.lower() for t in triggers if t]
        # the author's example that actually uses the triggers wins
        ornekler = sorted(ornekler, key=lambda o: -sum(1 for t in trig_l if t in o.lower()))
        govde = prompt_temizle(ornekler[0])
    elif meta:
        govde = prompt_temizle(meta.get("prompt") or "")
        if ornek_filtre and govde:
            govde = ornek_filtre(govde)   # e.g. drop incidental clothing on pose LoRAs
    trig = [t.strip() for t in triggers if t and t.strip()]
    if not govde:
        return None   # nothing beyond the trigger itself - not worth a note

    govde_l = govde.lower()
    eksik = [t for t in trig if t.lower() not in govde_l]
    parcalar = []
    parcalar.extend(eksik)
    if govde:
        parcalar.append(govde)
    w = agirlik if agirlik is not None else varsayilan_agirlik
    w_txt = ("%g" % w)
    satirlar = [f"<lora:{lora_adi}:{w_txt}>, " + ", ".join(parcalar)]

    if meta:
        neg = prompt_temizle(meta.get("negativePrompt") or "", limit=220)
        if neg:
            satirlar.append(f"Negative: {neg}")
        for key_meta, key_ayar in (("cfgScale", "cfg"), ("sampler", "sampler"), ("steps", "steps"), ("clipSkip", "clip_skip")):
            if key_ayar not in ayar and meta.get(key_meta) not in (None, ""):
                ayar[key_ayar] = str(meta.get(key_meta))
    ayar_parca = []
    if ayar.get("cfg"):
        ayar_parca.append(f"CFG {ayar['cfg']}")
    if ayar.get("sampler"):
        ayar_parca.append(ayar["sampler"])
    if ayar.get("steps"):
        ayar_parca.append(f"{ayar['steps']} steps")
    if ayar.get("clip_skip"):
        ayar_parca.append(f"Clip skip {ayar['clip_skip']}")
    if ayar_parca:
        satirlar.append("Settings: " + " · ".join(ayar_parca))
    return {"text": "\n".join(satirlar), "agirlik": agirlik}
