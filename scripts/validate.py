#!/usr/bin/env python3
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
READMES = (
    "README.md", "README.zh-CN.md", "README.zh-TW.md", "README.ja.md",
    "README.ko.md", "README.es.md", "README.pt.md", "README.fr.md", "README.de.md",
)
CATEGORIES = {
    "narration", "ads", "podcast", "character", "dialect-multilingual",
    "customer-service", "education", "social-video", "emotion-control",
}
ORIGINAL = "Freebeat original recipe"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ANCHOR = re.compile(r'^<a id="([^"]+)"></a>$', re.MULTILINE)
FREEBEAT_LINK = re.compile(r"\*\*\[[^\]\n]+\]\[freebeat\]\*\* <!-- freebeat -->")
FREEBEAT_DESTINATION = re.compile(r"^\[freebeat\]: [^\n]*$", re.MULTILINE)

PLUS_VOICES = {
    "longanhuan_v3.1", "longanlingxin_v3.1", "longanfengyue_v3.1", "xunanchuan_v3.1",
}
FLASH_VOICES = PLUS_VOICES | {
    "Emily_v3.1",
    "Luna_v3.1",
    "Eric_v3.1",
    "Luca_v3.1",
    "Abby_v3.1",
    "Annie_v3.1",
    "Ava_v3.1",
    "Beth_v3.1",
    "Betty_v3.1",
    "Cally_v3.1",
    "Cindy_v3.1",
    "Donna_v3.1",
    "Andy_v3.1",
    "Brian_v3.1",
    "David_v3.1",
    "qwen-audio-3.1-tts-flash-zora_bg",
    "qwen-audio-3.1-tts-flash-linde_nl",
    "qwen-audio-3.1-tts-flash-hajnal_hu",
    "qwen-audio-3.1-tts-flash-senin_ro",
    "qwen-audio-3.1-tts-flash-birk_da",
    "qwen-audio-3.1-tts-flash-lipa_hr",
    "qwen-audio-3.1-tts-flash-avgi_el",
    "qwen-audio-3.1-tts-flash-jitrenka_cs",
    "qwen-audio-3.1-tts-flash-solglimt_nn",
    "qwen-audio-3.1-tts-flash-glimma_sv",
    "qwen-audio-3.1-tts-flash-svar_hi",
    "qwen-audio-3.1-tts-flash-iskra_sk",
    "qwen-audio-3.1-tts-flash-aava_fi",
    "qwen-audio-3.1-tts-flash-sahar_ur",
    "qwen-audio-3.1-tts-flash-jasna_sr",
    "qwen-audio-3.1-tts-flash-brisa_es_mx",
    "qwen-audio-3.1-tts-flash-ausra_lt",
    "qwen-audio-3.1-tts-flash-rasa_lv",
    "qwen-audio-3.1-tts-flash-deniz_tr",
    "qwen-audio-3.1-tts-flash-ava_fa",
    "qwen-audio-3.1-tts-flash-or_he",
    "qwen-audio-3.1-tts-flash-ayalguu_mn",
    "qwen-audio-3.1-tts-flash-zarja_sl",
    "qwen-audio-3.1-tts-flash-ishiq_az",
    "qwen-audio-3.1-tts-flash-zorza_pl",
    "qwen-audio-3.1-tts-flash-alba_ca",
    "qwen-audio-3.1-tts-flash-romduol_km",
    "qwen-audio-3.1-tts-flash-aurora_pt_br",
    "qwen-audio-3.1-tts-flash-dao_lo",
    "qwen-audio-3.1-tts-flash-tsiskari_ka",
    "qwen-audio-3.1-tts-flash-lente_af",
    "qwen-audio-3.1-tts-flash-kiran_ne",
    "qwen-audio-3.1-tts-flash-zorka_be",
    "qwen-audio-3.1-tts-flash-nilaav_ml",
    "qwen-audio-3.1-tts-flash-staer_lb",
    "qwen-audio-3.1-tts-flash-drita_sq",
    "qwen-audio-3.1-tts-flash-nila_ta",
    "qwen-audio-3.1-tts-flash-aruna_si",
    "qwen-audio-3.1-tts-flash-vennela_te",
    "qwen-audio-3.1-tts-flash-sade_et",
    "qwen-audio-3.1-tts-flash-bituon_ceb",
    "qwen-audio-3.1-tts-flash-vedrina_bs",
    "qwen-audio-3.1-tts-flash-layaung_my",
    "qwen-audio-3.1-tts-flash-luys_hy",
    "qwen-audio-3.1-tts-flash-lumen_la",
    "qwen-audio-3.1-tts-flash-birta_is",
    "qwen-audio-3.1-tts-flash-zerniq_mt",
    "qwen-audio-3.1-tts-flash-nuru_sw",
    "qwen-audio-3.1-tts-flash-arai_kk",
    "qwen-audio-3.1-tts-flash-zetwal_crs",
    "qwen-audio-3.1-tts-flash-zoria_uk",
    "qwen-audio-3.1-tts-flash-nagi_ja",
    "qwen-audio-3.1-tts-flash-haneul_ko",
    "qwen-audio-3.1-tts-flash-aube_fr",
    "qwen-audio-3.1-tts-flash-lerche_de",
    "qwen-audio-3.1-tts-flash-veter_ru",
    "qwen-audio-3.1-tts-flash-rugiada_it",
    "qwen-audio-3.1-tts-flash-albor_es",
    "qwen-audio-3.1-tts-flash-farol_pt",
    "qwen-audio-3.1-tts-flash-naseem_ar",
    "qwen-audio-3.1-tts-flash-embun_id",
    "qwen-audio-3.1-tts-flash-may_vi",
    "qwen-audio-3.1-tts-flash-bayu_ms",
    "qwen-audio-3.1-tts-flash-sailom_th",
    "qwen-audio-3.1-tts-flash-hiraya_tl",
}
VOICES = {"plus": PLUS_VOICES, "flash": FLASH_VOICES}
LANGUAGES = {
    "Auto", "Chinese", "English", "Spanish", "Russian", "Italian",
    "French", "Korean", "Japanese", "German", "Portuguese", "Vietnamese",
    "Indonesian", "Arabic", "Malay", "Thai", "Filipino", "Other",
    "Cantonese", "Northeastern Chinese", "Gansu", "Guizhou", "Henan", "Hebei",
    "Hubei", "Hunan", "Ningxia", "Shaanxi", "Shanxi", "Shandong",
    "Qingdao", "Sichuan", "Chongqing", "Yunnan", "Jiangxi", "Zhejiang",
    "Ningbo", "Shanghainese",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def is_https_url(value):
    if not isinstance(value, str) or re.search(r"[\s<>()]", value):
        return False
    try:
        url = urlsplit(value)
        return url.scheme == "https" and bool(url.hostname) and url.username is None
    except ValueError:
        return False


def validate_recipe(recipe, index):
    require(isinstance(recipe, dict), f"recipe {index}: expected a JSON object")
    slug = recipe.get("slug")
    require(isinstance(slug, str) and SLUG.fullmatch(slug),
            f"recipe {index}: invalid slug {slug!r}")
    for field in ("title", "category", "text", "variant", "voice", "language",
                  "kind", "author", "source_url", "source_name", "source_author"):
        value = recipe.get(field)
        require(isinstance(value, str) and value.strip(),
                f"{slug}: missing or invalid {field}")
    require(recipe["category"] in CATEGORIES, f"{slug}: unknown category")
    require(1 <= len(recipe["text"]) <= 20_000, f"{slug}: text must be 1–20,000 characters")

    variant, voice, language = (recipe[key] for key in ("variant", "voice", "language"))
    require(variant in VOICES, f"{slug}: unknown variant {variant!r}")
    require(voice in VOICES[variant], f"{slug}: {voice!r} is not available on {variant}")
    require(language in LANGUAGES, f"{slug}: invalid fal language {language!r}")
    instruction = recipe.get("instruction")
    if instruction is not None:
        require(isinstance(instruction, str) and len(instruction) <= 1_000,
                f"{slug}: instruction must be a string of up to 1,000 characters")
        if language not in {"Auto", "Other"}:
            require(not re.search(rf"\b{re.escape(language)}\b", instruction, re.IGNORECASE),
                    f"{slug}: instruction repeats the value in language")

    require(recipe["kind"] in {"published", ORIGINAL}, f"{slug}: unknown provenance kind")
    author = "Freebeat" if recipe["kind"] == ORIGINAL else recipe["source_author"]
    require(recipe["author"] == author, f"{slug}: incorrect author attribution")
    require(is_https_url(recipe["source_url"]), f"{slug}: source_url must be a public HTTPS URL")
    if "audio_sample_url" in recipe:
        require(is_https_url(recipe["audio_sample_url"]), f"{slug}: invalid audio_sample_url")


def validate_catalog(recipes):
    require(isinstance(recipes, list) and recipes, "data/prompts.json: expected a non-empty recipe list")
    seen = set()
    for index, recipe in enumerate(recipes, start=1):
        validate_recipe(recipe, index)
        slug = recipe["slug"]
        require(slug not in seen, f"duplicate slug: {slug}")
        seen.add(slug)
        path = DATA / "prompts" / f"{slug}.txt"
        require(path.read_text(encoding="utf-8") == recipe["text"] + "\n",
                f"{path.relative_to(ROOT)}: spoken text differs from data/prompts.json")
    files = {path.stem for path in (DATA / "prompts").glob("*.txt")}
    require(files == seen, "data/prompts: recipe files differ from data/prompts.json")


def check_freebeat_destination(name, markdown, freebeat_url, refresh):
    updated, count = FREEBEAT_DESTINATION.subn(lambda _: f"[freebeat]: {freebeat_url}", markdown)
    require(count == 1, f"{name}: expected one Freebeat link destination")
    require(refresh or updated == markdown, f"{name}: Freebeat link differs from data/config.json")
    return updated


def validate_readme(name, markdown, recipes):
    anchors = list(ANCHOR.finditer(markdown))
    hero_end = anchors[0].start() if anchors else len(markdown)
    require(len(FREEBEAT_LINK.findall(markdown[:hero_end])) == 1,
            f"{name}: the hero needs one Freebeat link")
    blocks = {}
    for anchor, following in zip(anchors, anchors[1:] + [None]):
        slug = anchor[1]
        if slug.startswith("recipe-"):
            require(slug not in blocks, f"{name}: duplicate recipe anchor {slug}")
            end = following.start() if following else len(markdown)
            blocks[slug] = markdown[anchor.end():end]
    require(list(blocks) == [f"recipe-{recipe['slug']}" for recipe in recipes],
            f"{name}: recipe list or order differs from data/prompts.json")
    require(len(FREEBEAT_LINK.findall(markdown)) == len(recipes) + 1,
            f"{name}: expected one Freebeat link per recipe and one hero link")

    for recipe in recipes:
        slug = recipe["slug"]
        block = blocks[f"recipe-{slug}"]
        require(re.search(r"^### \S", block, re.MULTILINE), f"{name}: missing title for {slug}")
        required = [
            recipe["source_author"],
            recipe["author"],
            f"](data/prompts/{slug}.txt)",
            f"[{recipe['source_name']}]({recipe['source_url']})",
            f"`{recipe['variant']}`",
            f"`{recipe['voice']}`",
            f"`{recipe['language']}`",
            f"\n```text\n{recipe['text']}\n```\n",
        ]
        if recipe.get("instruction"):
            required.append(f"\n```text\n{recipe['instruction']}\n```\n")
        if recipe.get("audio_sample_url"):
            required.append(f"]({recipe['audio_sample_url']})")
        require(all(value in block for value in required), f"{name}: incomplete recipe {slug}")
        require(len(FREEBEAT_LINK.findall(block)) == 1,
                f"{name}: expected one Freebeat link for {slug}")


def check_sources(recipes):
    status_by_url = {}
    for url in sorted({recipe["source_url"] for recipe in recipes}):
        response = subprocess.run(
            ["curl", "--http1.1", "--location", "--max-redirs", "5", "--max-time", "25",
             "--silent", "--show-error", "--output", "/dev/null",
             "--write-out", "%{http_code}", "--", url],
            capture_output=True, text=True,
        )
        status = response.stdout.strip()
        require(response.returncode == 0 and re.fullmatch(r"[23][0-9]{2}", status),
                f"source check failed: {url} ({status or 'no HTTP status'}"
                f"{', ' + response.stderr.strip() if response.stderr.strip() else ''})")
        status_by_url[url] = int(status)
        print(f"HTTP {status} {url}")
    cache = DATA / "source-verification.json"
    contents = json.dumps(status_by_url, indent=2) + "\n"
    if cache.exists() and cache.read_text(encoding="utf-8") == contents:
        print(f"Verified {len(status_by_url)} source URLs. Cache unchanged.")
    else:
        cache.write_text(contents, encoding="utf-8")
        print(f"Verified {len(status_by_url)} source URLs. Updated data/source-verification.json.")


def main():
    parser = argparse.ArgumentParser(description="Validate the Qwen Audio 3.1 TTS recipe gallery.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check-sources", action="store_true", help="check live source URLs and update the status cache")
    mode.add_argument("--refresh-freebeat-links", action="store_true", help="refresh README and skill links from data/config.json")
    args = parser.parse_args()

    try:
        recipes = json.loads((DATA / "prompts.json").read_text(encoding="utf-8"))
        config = json.loads((DATA / "config.json").read_text(encoding="utf-8"))
        freebeat_url = config["freebeat_url"]
        require(is_https_url(freebeat_url), "data/config.json: invalid freebeat_url")
        validate_catalog(recipes)
        updates = {}
        for name in (*READMES, "SKILL.md"):
            path = ROOT / name
            markdown = path.read_text(encoding="utf-8")
            updated = check_freebeat_destination(name, markdown, freebeat_url, args.refresh_freebeat_links)
            if name in READMES:
                validate_readme(name, updated, recipes)
            if updated != markdown:
                updates[path] = updated
        for path, markdown in updates.items():
            path.write_text(markdown, encoding="utf-8")
        if args.refresh_freebeat_links:
            print(f"Refreshed Freebeat links in {len(updates)} Markdown files.")

        variants = Counter(recipe["variant"] for recipe in recipes)
        print(f"Validated {len(recipes)} recipes ({variants['plus']} Plus, {variants['flash']} Flash), "
              f"{len(READMES)} README files, and {len(recipes)} spoken-text files.")
        if args.check_sources:
            check_sources(recipes)
    except (KeyError, TypeError, ValueError, OSError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
