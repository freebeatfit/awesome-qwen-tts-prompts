[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Português](README.pt.md) | **Français** | [Deutsch](README.de.md)

# Recettes pour Qwen Audio 3.1 TTS

**[Essayez Qwen 3 TTS gratuitement sur Freebeat — Crédits gratuits à l’inscription, sans code →][freebeat]** <!-- freebeat -->

Découvrez 36 recettes gratuites pour Qwen Audio 3.1 TTS Plus et Flash, dont 31 créations de Freebeat et 5 exemples publiés. Choisissez un texte et [faites-le lire par Qwen 3 TTS sur Freebeat][freebeat]. Pour reprendre exactement la voix et la langue de la recette en 3.1, sélectionnez-les sur fal. Les deux versions sont arrivées sur fal le 8 décembre 2026.

Générez votre voix avec Qwen 3 TTS sur Freebeat dès maintenant : crédits gratuits à l’inscription, génération en un clic, sans code ni clé API. Qwen Audio 3.1 TTS arrive bientôt sur Freebeat.

| L’outil Freebeat en un clic (disponible aujourd’hui) | Ce README (réglages API 3.1) |
| --- | --- |
| [Commencer gratuitement sur Freebeat →][freebeat] Crédits gratuits à l’inscription : collez le texte, choisissez une voix Qwen 3 TTS et générez sans code. | Parcourez, enregistrez et copiez les réglages 3.1 pour fal. |

## Choisir une version

[Essayer Qwen 3 TTS gratuitement sur Freebeat (sans code, 3.1 bientôt)][freebeat]

- **[Plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus)** · 4 voix système · $0.03 pour 1 000 caractères en entrée
- **[Flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash)** · 84 voix système · $0.23 par million de jetons en entrée + $1.87 par million de jetons en sortie

Qwen Audio 3.1 TTS prend en charge 38 langues. Les deux versions renvoient un WAV mono à 24 kHz. La durée dépend du texte. Envoyez de 1 à 20 000 caractères dans `text` et jusqu’à 1 000 dans le champ facultatif `instruction`. Indiquez la langue ou le dialecte dans `language` et l’interprétation dans `instruction`.

[Plus API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api) · [Flash API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api) · [Liste officielle des voix](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

## Parcourir les recettes

- [Narration et livres audio](#narration) (4)
- [Publicités et promotions](#ads) (4)
- [Podcasts](#podcast) (4)
- [Personnages et rôles](#character) (4)
- [Dialectes et contenus multilingues](#dialect-multilingual) (4)
- [Service client](#customer-service) (4)
- [Éducation](#education) (4)
- [Voix off pour les réseaux sociaux](#social-video) (4)
- [Contrôle des émotions](#emotion-control) (4)
- [Installer comme compétence](#install-as-a-skill)

Les exemples publiés conservent le texte du fournisseur, avec des réglages adaptés à fal. Les recettes originales de Freebeat citent le catalogue officiel des voix ou la documentation de l’API. Les textes et les consignes d’interprétation restent identiques dans chaque édition.

<a id="narration"></a>
## Narration et livres audio

<a id="recipe-the-night-train"></a>
### Le train de nuit

`plus` · `xunanchuan_v3.1` · `English`

[Fichier du texte](data/prompts/the-night-train.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.
```

**Consigne d’interprétation**

```text
Read like the opening of a quiet mystery. Leave a full breath after Mara's name and slow down as the lights go out. Keep the last clause intimate and matter-of-fact.
```

</details>

<a id="recipe-the-letter-in-the-drawer"></a>
### La lettre dans le tiroir

`plus` · `longanlingxin_v3.1` · `Chinese`

[Fichier du texte](data/prompts/the-letter-in-the-drawer.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
搬家那天，我在抽屉最里面摸到一封信。纸已经发黄，信封上却还是我小时候的字。那时候我以为，只要写下地址，就一定会有人回信。
```

**Consigne d’interprétation**

```text
像在讲一件记了很多年的小事。第一句平稳，发现笔迹时轻轻停一下。最后一句保留小时候的笃定，声音慢慢收住。
```

</details>

<a id="recipe-the-tide-goes-out"></a>
### Quand la marée descend

`plus` · `longanhuan_v3.1` · `English`

[Fichier du texte](data/prompts/the-tide-goes-out.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
At low tide, the pools stay warm long after the sea has pulled away. Kneel beside one and wait. The longer your shadow holds still, the more of the little world below it begins to move.
```

**Consigne d’interprétation**

```text
Begin at an unhurried documentary pace. Give the short second sentence a beat of silence, then make the last sentence sound like a small discovery.
```

</details>

<a id="recipe-rain-on-the-roof"></a>
### La pluie sur le toit

`flash` · `Beth_v3.1` · `English`

[Fichier du texte](data/prompts/rain-on-the-roof.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
It rained all night. By breakfast, every leaf in the courtyard had turned its bright side up, and the neighbor had set an empty mug on the step to catch the last few drops.
```

**Consigne d’interprétation**

```text
Read softly at an even pace. Give the first sentence room, then carry the rest on a single easy arc. Land gently on the last three words.
```

</details>

<a id="ads"></a>
## Publicités et promotions

<a id="recipe-first-loaf"></a>
### Le premier pain de la journée

`plus` · `longanfengyue_v3.1` · `Chinese`

[Fichier du texte](data/prompts/first-loaf.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
街角那盏灯亮了，第一炉面包也刚出炉。路过就进来坐坐。给今天留五分钟，给自己留一块热乎的。
```

**Consigne d’interprétation**

```text
用门店刚开门时招呼熟客的语气。第一句说出刚出炉的温度，第二句像邀请，末句慢一点，把两处‘留’说清楚。
```

</details>

<a id="recipe-coffee-before-the-noise"></a>
### Un café avant le bruit

`flash` · `Emily_v3.1` · `English`

[Fichier du texte](data/prompts/coffee-before-the-noise.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Before the messages and the meetings, there’s this. Fresh coffee, a warm mug, and one minute to yourself. Make that minute count.
```

**Consigne d’interprétation**

```text
Open close to the mic and pause after ‘this’. Let the middle sentence feel like three small luxuries. Land the final line with a warm smile.
```

</details>

<a id="recipe-bike-in-the-city"></a>
### Un vélo pour la ville

`flash` · `qwen-audio-3.1-tts-flash-brisa_es_mx` · `Spanish`

[Fichier du texte](data/prompts/bike-in-the-city.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
¿Otra vez el tráfico? Deja el coche en casa. Con una bici ligera, el camino al trabajo también puede ser tu parte favorita del día.
```

**Consigne d’interprétation**

```text
Sound like a friend who has found a better commute. Make the opening question dry, take a short beat, then brighten naturally through the last sentence.
```

</details>

<a id="recipe-weekend-trail"></a>
### Le sentier du week-end

`flash` · `qwen-audio-3.1-tts-flash-aube_fr` · `French`

[Fichier du texte](data/prompts/weekend-trail.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Samedi matin, laissez le bruit de la ville derrière vous. Glissez une gourde dans votre sac et suivez le sentier jusqu’au lac. Le week-end commence ici.
```

**Consigne d’interprétation**

```text
Start with the pleasure of leaving town, pick up slightly on the two actions and settle into a confident, easy close.
```

</details>

<a id="podcast"></a>
## Podcasts

<a id="recipe-fal-welcome-plus"></a>
### Message d’accueil sur fal · Plus

`plus` · `longanhuan_v3.1` · `English`

[Fichier du texte](data/prompts/fal-welcome-plus.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Exemple publié · fal · [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/examples) · [Écouter le WAV officiel](https://v3b.fal.media/files/b/0ab58837/b2-JgmhjjH-su-BqIDCr-_bagupN8J.wav)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**Consigne d’interprétation**

Laissez `instruction` vide.

</details>

<a id="recipe-fal-welcome-flash"></a>
### Message d’accueil sur fal · Flash

`flash` · `longanhuan_v3.1` · `English`

[Fichier du texte](data/prompts/fal-welcome-flash.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Exemple publié · fal · [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/examples) · [Écouter le WAV officiel](https://v3b.fal.media/files/b/0ab5882f/-bgIuJisJwl_f0RDzG1z2_6jbHmoIb.wav)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**Consigne d’interprétation**

Laissez `instruction` vide.

</details>

<a id="recipe-the-first-good-question"></a>
### La première bonne question

`flash` · `Eric_v3.1` · `English`

[Fichier du texte](data/prompts/the-first-good-question.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Today we’re talking to a street photographer who took the same walk every morning for ten years. I want to start with the very first day. What made you turn left?
```

**Consigne d’interprétation**

```text
Sound like a host who knows the guest well. Move briskly through the introduction, pause before the question and leave the ending open for an answer.
```

</details>

<a id="recipe-hidden-kitchen-radio"></a>
### La radio de la cuisine

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[Fichier du texte](data/prompts/hidden-kitchen-radio.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Hoje, a nossa história começa num rádio de cozinha. Toda manhã, às seis, ele anunciava a previsão do tempo. Numa terça-feira, alguém do outro lado pediu ajuda.
```

**Consigne d’interprétation**

```text
Give the first two sentences the rhythm of a familiar morning. Pause before the day of the week, then deliver the last clause with quiet urgency.
```

</details>

<a id="character"></a>
## Personnages et rôles

<a id="recipe-keeper-of-the-map"></a>
### Le gardien de la carte

`plus` · `xunanchuan_v3.1` · `Chinese`

[Fichier du texte](data/prompts/keeper-of-the-map.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
这张地图只画了回去的路。你要往前走，就得自己记住每一个转弯。拿着吧，我已经记得够多了。
```

**Consigne d’interprétation**

```text
老人说话简短，平静，有分量。第二句像认真交代一件要紧事，‘拿着吧’停一下再往下说，尾句带一点笑意。
```

</details>

<a id="recipe-robot-with-a-plant"></a>
### Un robot trouve une plante

`flash` · `Andy_v3.1` · `English`

[Fichier du texte](data/prompts/robot-with-a-plant.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Unidentified object. Green. Damp. Requesting instructions. Oh. You call it a leaf. May I keep it?
```

**Consigne d’interprétation**

```text
Start clipped and precise, with separate beats for the observations. Let ‘Oh’ be the first hint of wonder, then ask the last question with hesitant warmth.
```

</details>

<a id="recipe-ghosts-work-nights"></a>
### Les fantômes travaillent de nuit

`flash` · `Donna_v3.1` · `English`

[Fichier du texte](data/prompts/ghosts-work-nights.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Yes, I can walk through walls. No, that doesn’t mean I can find your keys. I’m dead, Martin. I’m not organized.
```

**Consigne d’interprétation**

```text
Play an exhausted roommate. Keep the first two lines flat and patient. Pause after Martin's name and let the last sentence land with dry certainty.
```

</details>

<a id="recipe-last-gate"></a>
### La dernière porte

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[Fichier du texte](data/prompts/last-gate.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
門を閉めるのは、月が屋根の向こうに隠れてから。それまでは、誰が来ても名前を聞かないで。
```

**Consigne d’interprétation**

```text
Speak quietly as a gatekeeper giving precise orders. Give the first sentence a steady pace. Lower the voice on the final warning, without raising the tempo.
```

</details>

<a id="dialect-multilingual"></a>
## Dialectes et contenus multilingues

<a id="recipe-shanghainese-good-weather"></a>
### Une belle journée en shanghaïen

`flash` · `longanlingxin_v3.1` · `Shanghainese`

[Fichier du texte](data/prompts/shanghainese-good-weather.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Exemple publié · QwenCloud · [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
侬好，今朝天气蛮好。
```

**Consigne d’interprétation**

Laissez `instruction` vide.

</details>

<a id="recipe-cantonese-market-morning"></a>
### Un matin au marché

`flash` · `longanhuan_v3.1` · `Cantonese`

[Fichier du texte](data/prompts/cantonese-market-morning.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
早晨呀！啱啱蒸好嘅蝦餃，仲熱㗎。你要唔要試一籠？
```

**Consigne d’interprétation**

```text
像街市早上见到熟客。打招呼利落，介绍点心时带笑，最后一句顺势问出口。
```

</details>

<a id="recipe-dutch-platform-change"></a>
### Changement de quai pour Utrecht

`flash` · `qwen-audio-3.1-tts-flash-linde_nl` · `Other`

[Fichier du texte](data/prompts/dutch-platform-change.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
De trein naar Utrecht vertrekt vandaag van spoor vier. Volg de borden naar het andere perron.
```

**Consigne d’interprétation**

```text
Use a clear public-announcement voice. Pause before the platform number, then slow down for the direction in the final sentence.
```

</details>

<a id="recipe-korean-museum-window"></a>
### La fenêtre dans la galerie

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[Fichier du texte](data/prompts/korean-museum-window.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
그림 속 창문을 자세히 보세요. 창밖에는 비가 내리지만, 방 안의 화분에는 햇빛이 비치고 있어요. 화가는 왜 이렇게 그렸을까요?
```

**Consigne d’interprétation**

```text
Speak like a museum guide sharing one detail at a time. Leave room to look after the opening sentence, and finish the question with genuine curiosity.
```

</details>

<a id="customer-service"></a>
## Service client

<a id="recipe-qwencloud-welcome"></a>
### Bienvenue sur QwenCloud

`flash` · `longanhuan_v3.1` · `English`

[Fichier du texte](data/prompts/qwencloud-welcome.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Exemple publié · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Hello, welcome to QwenCloud.
```

**Consigne d’interprétation**

Laissez `instruction` vide.

</details>

<a id="recipe-reset-link"></a>
### Le lien pour réinitialiser le mot de passe

`flash` · `Annie_v3.1` · `English`

[Fichier du texte](data/prompts/reset-link.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
I’ve sent a new sign-in link to your email. Open the newest message and tap the button once. If it’s not there in a minute, I’ll help you check what happened.
```

**Consigne d’interprétation**

```text
Sound calm and helpful. Allow a beat after the first sentence. Make the two actions sound simple, then close with steady reassurance.
```

</details>

<a id="recipe-delayed-delivery"></a>
### Des nouvelles de la livraison

`flash` · `longanlingxin_v3.1` · `Chinese`

[Fichier du texte](data/prompts/delayed-delivery.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
让您多等了一天，抱歉。包裹现在已经到了本地配送站。今天下午四点前，我会再给您一次更新。
```

**Consigne d’interprétation**

```text
先把道歉说完整，再清楚交代包裹到哪儿了。读到‘下午四点前’略放慢，最后一句语气笃定。
```

</details>

<a id="recipe-billing-check"></a>
### Vérifier un prélèvement

`flash` · `qwen-audio-3.1-tts-flash-lerche_de` · `German`

[Fichier du texte](data/prompts/billing-check.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Ich prüfe die Abbuchung für Sie. Halten Sie bitte das Datum und den Betrag bereit. Ihre Kartennummer brauche ich dafür nicht.
```

**Consigne d’interprétation**

```text
Use an even, considerate service tone. Give ‘Datum’ and ‘Betrag’ equal weight, then reassure the listener gently on the last line.
```

</details>

<a id="education"></a>
## Éducation

<a id="recipe-where-the-puddle-goes"></a>
### Où est passée la flaque ?

`plus` · `longanhuan_v3.1` · `Chinese`

[Fichier du texte](data/prompts/where-the-puddle-goes.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
雨停以后，地上的水坑越来越小。水去哪儿了呢？有一部分变成了看不见的水蒸气，跑进了空气里。
```

**Consigne d’interprétation**

```text
像蹲在水坑旁和小朋友聊天。问完停两拍。说到‘水蒸气’时放慢，让后面那句话接得轻松。
```

</details>

<a id="recipe-pizza-fractions"></a>
### Apprendre les fractions avec une pizza

`flash` · `Brian_v3.1` · `English`

[Fichier du texte](data/prompts/pizza-fractions.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Cut a pizza into four equal slices. If you take one, you have one fourth. If a friend takes two of the slices, what fraction of the whole pizza did they take?
```

**Consigne d’interprétation**

```text
Teach with a relaxed classroom voice. Give ‘equal’ a light stress, wait after ‘one fourth’, then end the question slowly enough for a learner to hold it in mind.
```

</details>

<a id="recipe-four-seasons"></a>
### Pourquoi y a-t-il des saisons ?

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[Fichier du texte](data/prompts/four-seasons.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
지구는 살짝 기울어진 채 태양 주위를 돌아요. 그래서 같은 곳에서도 여름에는 햇빛이 더 곧게 내리쬐고, 겨울에는 더 비스듬히 비쳐요.
```

**Consigne d’interprétation**

```text
Teach one clear idea per sentence. Keep the opening even, then make the contrast between the two seasons audible through matching pauses.
```

</details>

<a id="recipe-moon-shape"></a>
### Pourquoi la Lune change d’apparence

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[Fichier du texte](data/prompts/moon-shape.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Às vezes, a Lua parece uma fatia fina. Em outras noites, parece um disco inteiro. Ela continua com a mesma forma. O que muda é a parte iluminada que conseguimos ver.
```

**Consigne d’interprétation**

```text
Give the two shapes distinct little rises in pitch. Pause before the explanation. Slow slightly on the last sentence so the contrast is easy to follow.
```

</details>

<a id="social-video"></a>
## Voix off pour les réseaux sociaux

<a id="recipe-clay-before-and-after"></a>
### De la motte d’argile à la tasse

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[Fichier du texte](data/prompts/clay-before-and-after.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (QwenCloud) : [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
ただの土のかたまりが、コーヒーカップになるまで。形を作ったら、ひと晩休ませます。翌朝、底を削ると、ようやくカップらしくなってきました。
```

**Consigne d’interprétation**

```text
Make the first line a quick hook. Give the overnight pause real space. Let the last clause open up like a reveal timed to the finished cup.
```

</details>

<a id="recipe-clear-a-corner"></a>
### Libérer un coin de la pièce

`flash` · `Luna_v3.1` · `English`

[Fichier du texte](data/prompts/clear-a-corner.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
This used to be where everything went when it had nowhere else to go. I moved the chair, gave the lamp a spot, and left the rest empty. Now it’s where I sit after dinner.
```

**Consigne d’interprétation**

```text
Open like a candid confession. Give the three changes distinct beats for jump cuts, then take the last sentence down to an easy, satisfied close.
```

</details>

<a id="recipe-little-kitchen-hack"></a>
### La planche à découper qui glisse

`flash` · `longanhuan_v3.1` · `Chinese`

[Fichier du texte](data/prompts/little-kitchen-hack.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
案板一推就跑？垫一张打湿拧干的厨房纸。现在再切，一点都不滑。
```

**Consigne d’interprétation**

```text
第一句干脆抓人，动作交代清楚，‘现在再切’后留半拍给画面，最后像亲手验证过一样落下来。
```

</details>

<a id="recipe-same-street-new-light"></a>
### Même rue, autre lumière

`flash` · `Ava_v3.1` · `English`

[Fichier du texte](data/prompts/same-street-new-light.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
Same street, twenty minutes later. The shop clocks haven’t moved much, but the whole block has turned gold. Wait for the bus to pass. There it is.
```

**Consigne d’interprétation**

```text
Start with fast observational energy. Slow down on the light change, hold a beat for the passing bus, then let the last three words slip out quietly.
```

</details>

<a id="emotion-control"></a>
## Contrôle des émotions

<a id="recipe-serious-then-excited"></a>
### Du sérieux à l’enthousiasme

`flash` · `longanhuan_v3.1` · `Chinese`

[Fichier du texte](data/prompts/serious-then-excited.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Exemple publié · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

**Les balises d’émotion intégrées de QwenCloud restent à tester sur fal.**

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
[serious]请注意安全事项。[excited]好了，现在让我们开始吧！
```

**Consigne d’interprétation**

Laissez `instruction` vide.

</details>

<a id="recipe-the-call-came-through"></a>
### L’appel tant attendu

`plus` · `longanlingxin_v3.1` · `English`

[Fichier du texte](data/prompts/the-call-came-through.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
I just heard back. They found the dog. He was asleep in the laundry room the whole time.
```

**Consigne d’interprétation**

```text
Begin breathless but quiet. After ‘found the dog’, release the tension in a small exhale. Let the detail about the laundry room bring out a real smile.
```

</details>

<a id="recipe-last-light-in-the-window"></a>
### La dernière lumière à la fenêtre

`plus` · `longanfengyue_v3.1` · `Chinese`

[Fichier du texte](data/prompts/last-light-in-the-window.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
她走以后，我还是会把窗边那盏灯留到很晚。昨夜忘了开，走到楼下才发现，原来那个窗口也会暗。
```

**Consigne d’interprétation**

```text
情绪克制，像说给自己听。第一句平稳，第二句在‘才发现’后留一小段空白，把最后两个字轻轻放下。
```

</details>

<a id="recipe-wonder-under-your-breath"></a>
### L’émerveillement à voix basse

`flash` · `Luca_v3.1` · `English`

[Fichier du texte](data/prompts/wonder-under-your-breath.txt) · **[Générez une voix avec Qwen 3 TTS sur Freebeat · Crédits gratuits à l’inscription →][freebeat]** <!-- freebeat --> · Recette originale de Freebeat · Freebeat · Documentation (fal) : [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>Copier la recette</summary>

**Texte à lire**

```text
I thought it was a reflection. Then the lights blinked, one after another, all the way across the water. Someone on the other shore was answering us.
```

**Consigne d’interprétation**

```text
Start skeptical and subdued. Give ‘one after another’ the growing momentum of a discovery. End with quiet awe, as if saying it any louder might break the moment.
```

</details>

<a id="install-as-a-skill"></a>
## Installer comme compétence

[Installer comme compétence](SKILL.md) · [Catalogue JSON](data/prompts.json)

Utilisez les recettes dans Claude Code ou Codex, ou générez dès maintenant en un clic : **[Essayez Qwen 3 TTS gratuitement sur Freebeat (crédits gratuits à l’inscription) →][freebeat]** (Qwen Audio 3.1 TTS bientôt disponible).

Ajoutez une étoile au dépôt pour le retrouver.

[freebeat]: https://freebeat.ai/music-generator/qwen-audio-3.1-tts
