[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [한국어](README.ko.md) | [Español](README.es.md) | [Português](README.pt.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# Qwen Audio 3.1 TTS レシピ集

**[Freebeat で Qwen 3 TTS を無料で試す — 登録で無料クレジット・コード不要 →][freebeat]** <!-- freebeat -->

Qwen Audio 3.1 TTS Plus と Flash 向けの無料レシピは全36件。Freebeat オリジナル31件と公開例5件を収録しています。台本を選んで[Freebeat の Qwen 3 TTS で音声を生成][freebeat]できます。3.1 の音声と言語をレシピどおりに指定するには fal を使います。両モデルは 2026 年 12 月 8 日に fal で公開されました。

今すぐ Freebeat で Qwen 3 TTS を生成——登録時に無料クレジット付与、コードも API キーも不要でワンクリック出力。Qwen Audio 3.1 TTS も Freebeat に近日登場します。

| Freebeat のワンクリックツール（今すぐ利用可能） | この README（3.1 API 設定） |
| --- | --- |
| [Freebeat で無料スタート →][freebeat] 登録で無料クレジット獲得。台本を貼り付けて Qwen 3 TTS 音声を選び、コード不要で即生成。 | レシピを探してブックマークし、fal 用の 3.1 設定をコピー。 |

## モデルを選ぶ

[Freebeat で Qwen 3 TTS を無料で試す（コード不要・3.1 近日登場）][freebeat]

- **[Plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus)** · 4 種類のシステム音声 · $0.03 入力 1,000 文字あたり
- **[Flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash)** · 84 種類のシステム音声 · $0.23 入力 100 万トークンあたり ＋ 出力 100 万トークンあたり $1.87

Qwen Audio 3.1 TTS は38言語に対応しています。どちらも 24 kHz のモノラル WAV を出力し、長さは台本に応じて変わります。`text` は 1〜20,000 文字、任意の `instruction` は最大 1,000 文字です。言語や方言は `language` に、読み方は `instruction` に指定します。

[Plus API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api) · [Flash API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api) · [公式音声一覧](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

## レシピを探す

- [ナレーション・オーディオブック](#narration) (4)
- [広告・プロモーション](#ads) (4)
- [ポッドキャスト](#podcast) (4)
- [キャラクター・役柄](#character) (4)
- [方言・多言語](#dialect-multilingual) (4)
- [カスタマーサポート](#customer-service) (4)
- [教育](#education) (4)
- [SNS 動画のナレーション](#social-video) (4)
- [感情表現](#emotion-control) (4)
- [スキルとしてインストール](#install-as-a-skill)

公開例では元の台本をそのまま使い、設定を fal の形式に合わせています。Freebeat のオリジナルレシピには公式の音声一覧または API ドキュメントを記載しています。台本と読み方の指示は全言語版で共通です。

<a id="narration"></a>
## ナレーション・オーディオブック

<a id="recipe-the-night-train"></a>
### 夜行列車

`plus` · `xunanchuan_v3.1` · `English`

[台本ファイル](data/prompts/the-night-train.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.
```

**読み方の指示**

```text
Read like the opening of a quiet mystery. Leave a full breath after Mara's name and slow down as the lights go out. Keep the last clause intimate and matter-of-fact.
```

</details>

<a id="recipe-the-letter-in-the-drawer"></a>
### 引き出しの手紙

`plus` · `longanlingxin_v3.1` · `Chinese`

[台本ファイル](data/prompts/the-letter-in-the-drawer.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
搬家那天，我在抽屉最里面摸到一封信。纸已经发黄，信封上却还是我小时候的字。那时候我以为，只要写下地址，就一定会有人回信。
```

**読み方の指示**

```text
像在讲一件记了很多年的小事。第一句平稳，发现笔迹时轻轻停一下。最后一句保留小时候的笃定，声音慢慢收住。
```

</details>

<a id="recipe-the-tide-goes-out"></a>
### 潮が引くとき

`plus` · `longanhuan_v3.1` · `English`

[台本ファイル](data/prompts/the-tide-goes-out.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
At low tide, the pools stay warm long after the sea has pulled away. Kneel beside one and wait. The longer your shadow holds still, the more of the little world below it begins to move.
```

**読み方の指示**

```text
Begin at an unhurried documentary pace. Give the short second sentence a beat of silence, then make the last sentence sound like a small discovery.
```

</details>

<a id="recipe-rain-on-the-roof"></a>
### 屋根を打つ雨

`flash` · `Beth_v3.1` · `English`

[台本ファイル](data/prompts/rain-on-the-roof.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
It rained all night. By breakfast, every leaf in the courtyard had turned its bright side up, and the neighbor had set an empty mug on the step to catch the last few drops.
```

**読み方の指示**

```text
Read softly at an even pace. Give the first sentence room, then carry the rest on a single easy arc. Land gently on the last three words.
```

</details>

<a id="ads"></a>
## 広告・プロモーション

<a id="recipe-first-loaf"></a>
### 朝一番のパン

`plus` · `longanfengyue_v3.1` · `Chinese`

[台本ファイル](data/prompts/first-loaf.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
街角那盏灯亮了，第一炉面包也刚出炉。路过就进来坐坐。给今天留五分钟，给自己留一块热乎的。
```

**読み方の指示**

```text
用门店刚开门时招呼熟客的语气。第一句说出刚出炉的温度，第二句像邀请，末句慢一点，把两处‘留’说清楚。
```

</details>

<a id="recipe-coffee-before-the-noise"></a>
### 一日が騒がしくなる前のコーヒー

`flash` · `Emily_v3.1` · `English`

[台本ファイル](data/prompts/coffee-before-the-noise.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Before the messages and the meetings, there’s this. Fresh coffee, a warm mug, and one minute to yourself. Make that minute count.
```

**読み方の指示**

```text
Open close to the mic and pause after ‘this’. Let the middle sentence feel like three small luxuries. Land the final line with a warm smile.
```

</details>

<a id="recipe-bike-in-the-city"></a>
### 街を走る自転車

`flash` · `qwen-audio-3.1-tts-flash-brisa_es_mx` · `Spanish`

[台本ファイル](data/prompts/bike-in-the-city.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
¿Otra vez el tráfico? Deja el coche en casa. Con una bici ligera, el camino al trabajo también puede ser tu parte favorita del día.
```

**読み方の指示**

```text
Sound like a friend who has found a better commute. Make the opening question dry, take a short beat, then brighten naturally through the last sentence.
```

</details>

<a id="recipe-weekend-trail"></a>
### 週末のハイキング

`flash` · `qwen-audio-3.1-tts-flash-aube_fr` · `French`

[台本ファイル](data/prompts/weekend-trail.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Samedi matin, laissez le bruit de la ville derrière vous. Glissez une gourde dans votre sac et suivez le sentier jusqu’au lac. Le week-end commence ici.
```

**読み方の指示**

```text
Start with the pleasure of leaving town, pick up slightly on the two actions and settle into a confident, easy close.
```

</details>

<a id="podcast"></a>
## ポッドキャスト

<a id="recipe-fal-welcome-plus"></a>
### fal のあいさつ · Plus

`plus` · `longanhuan_v3.1` · `English`

[台本ファイル](data/prompts/fal-welcome-plus.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · 公開例 · fal · [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/examples) · [公式 WAV を再生](https://v3b.fal.media/files/b/0ab58837/b2-JgmhjjH-su-BqIDCr-_bagupN8J.wav)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**読み方の指示**

`instruction` は空欄のままにします。

</details>

<a id="recipe-fal-welcome-flash"></a>
### fal のあいさつ · Flash

`flash` · `longanhuan_v3.1` · `English`

[台本ファイル](data/prompts/fal-welcome-flash.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · 公開例 · fal · [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/examples) · [公式 WAV を再生](https://v3b.fal.media/files/b/0ab5882f/-bgIuJisJwl_f0RDzG1z2_6jbHmoIb.wav)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**読み方の指示**

`instruction` は空欄のままにします。

</details>

<a id="recipe-the-first-good-question"></a>
### 最初のいい質問

`flash` · `Eric_v3.1` · `English`

[台本ファイル](data/prompts/the-first-good-question.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Today we’re talking to a street photographer who took the same walk every morning for ten years. I want to start with the very first day. What made you turn left?
```

**読み方の指示**

```text
Sound like a host who knows the guest well. Move briskly through the introduction, pause before the question and leave the ending open for an answer.
```

</details>

<a id="recipe-hidden-kitchen-radio"></a>
### 台所のラジオ

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[台本ファイル](data/prompts/hidden-kitchen-radio.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Hoje, a nossa história começa num rádio de cozinha. Toda manhã, às seis, ele anunciava a previsão do tempo. Numa terça-feira, alguém do outro lado pediu ajuda.
```

**読み方の指示**

```text
Give the first two sentences the rhythm of a familiar morning. Pause before the day of the week, then deliver the last clause with quiet urgency.
```

</details>

<a id="character"></a>
## キャラクター・役柄

<a id="recipe-keeper-of-the-map"></a>
### 地図を守る人

`plus` · `xunanchuan_v3.1` · `Chinese`

[台本ファイル](data/prompts/keeper-of-the-map.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
这张地图只画了回去的路。你要往前走，就得自己记住每一个转弯。拿着吧，我已经记得够多了。
```

**読み方の指示**

```text
老人说话简短，平静，有分量。第二句像认真交代一件要紧事，‘拿着吧’停一下再往下说，尾句带一点笑意。
```

</details>

<a id="recipe-robot-with-a-plant"></a>
### 植物を見つけたロボット

`flash` · `Andy_v3.1` · `English`

[台本ファイル](data/prompts/robot-with-a-plant.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Unidentified object. Green. Damp. Requesting instructions. Oh. You call it a leaf. May I keep it?
```

**読み方の指示**

```text
Start clipped and precise, with separate beats for the observations. Let ‘Oh’ be the first hint of wonder, then ask the last question with hesitant warmth.
```

</details>

<a id="recipe-ghosts-work-nights"></a>
### 幽霊も夜勤する

`flash` · `Donna_v3.1` · `English`

[台本ファイル](data/prompts/ghosts-work-nights.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Yes, I can walk through walls. No, that doesn’t mean I can find your keys. I’m dead, Martin. I’m not organized.
```

**読み方の指示**

```text
Play an exhausted roommate. Keep the first two lines flat and patient. Pause after Martin's name and let the last sentence land with dry certainty.
```

</details>

<a id="recipe-last-gate"></a>
### 最後の門

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[台本ファイル](data/prompts/last-gate.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
門を閉めるのは、月が屋根の向こうに隠れてから。それまでは、誰が来ても名前を聞かないで。
```

**読み方の指示**

```text
Speak quietly as a gatekeeper giving precise orders. Give the first sentence a steady pace. Lower the voice on the final warning, without raising the tempo.
```

</details>

<a id="dialect-multilingual"></a>
## 方言・多言語

<a id="recipe-shanghainese-good-weather"></a>
### 上海語で交わすいい天気のあいさつ

`flash` · `longanlingxin_v3.1` · `Shanghainese`

[台本ファイル](data/prompts/shanghainese-good-weather.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · 公開例 · QwenCloud · [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
侬好，今朝天气蛮好。
```

**読み方の指示**

`instruction` は空欄のままにします。

</details>

<a id="recipe-cantonese-market-morning"></a>
### 朝の市場

`flash` · `longanhuan_v3.1` · `Cantonese`

[台本ファイル](data/prompts/cantonese-market-morning.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
早晨呀！啱啱蒸好嘅蝦餃，仲熱㗎。你要唔要試一籠？
```

**読み方の指示**

```text
像街市早上见到熟客。打招呼利落，介绍点心时带笑，最后一句顺势问出口。
```

</details>

<a id="recipe-dutch-platform-change"></a>
### ユトレヒト行きの発車ホーム変更

`flash` · `qwen-audio-3.1-tts-flash-linde_nl` · `Other`

[台本ファイル](data/prompts/dutch-platform-change.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
De trein naar Utrecht vertrekt vandaag van spoor vier. Volg de borden naar het andere perron.
```

**読み方の指示**

```text
Use a clear public-announcement voice. Pause before the platform number, then slow down for the direction in the final sentence.
```

</details>

<a id="recipe-korean-museum-window"></a>
### 絵の中の窓

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[台本ファイル](data/prompts/korean-museum-window.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
그림 속 창문을 자세히 보세요. 창밖에는 비가 내리지만, 방 안의 화분에는 햇빛이 비치고 있어요. 화가는 왜 이렇게 그렸을까요?
```

**読み方の指示**

```text
Speak like a museum guide sharing one detail at a time. Leave room to look after the opening sentence, and finish the question with genuine curiosity.
```

</details>

<a id="customer-service"></a>
## カスタマーサポート

<a id="recipe-qwencloud-welcome"></a>
### QwenCloud へようこそ

`flash` · `longanhuan_v3.1` · `English`

[台本ファイル](data/prompts/qwencloud-welcome.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · 公開例 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Hello, welcome to QwenCloud.
```

**読み方の指示**

`instruction` は空欄のままにします。

</details>

<a id="recipe-reset-link"></a>
### パスワード再設定リンク

`flash` · `Annie_v3.1` · `English`

[台本ファイル](data/prompts/reset-link.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
I’ve sent a new sign-in link to your email. Open the newest message and tap the button once. If it’s not there in a minute, I’ll help you check what happened.
```

**読み方の指示**

```text
Sound calm and helpful. Allow a beat after the first sentence. Make the two actions sound simple, then close with steady reassurance.
```

</details>

<a id="recipe-delayed-delivery"></a>
### 配達状況のお知らせ

`flash` · `longanlingxin_v3.1` · `Chinese`

[台本ファイル](data/prompts/delayed-delivery.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
让您多等了一天，抱歉。包裹现在已经到了本地配送站。今天下午四点前，我会再给您一次更新。
```

**読み方の指示**

```text
先把道歉说完整，再清楚交代包裹到哪儿了。读到‘下午四点前’略放慢，最后一句语气笃定。
```

</details>

<a id="recipe-billing-check"></a>
### 引き落としの確認

`flash` · `qwen-audio-3.1-tts-flash-lerche_de` · `German`

[台本ファイル](data/prompts/billing-check.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Ich prüfe die Abbuchung für Sie. Halten Sie bitte das Datum und den Betrag bereit. Ihre Kartennummer brauche ich dafür nicht.
```

**読み方の指示**

```text
Use an even, considerate service tone. Give ‘Datum’ and ‘Betrag’ equal weight, then reassure the listener gently on the last line.
```

</details>

<a id="education"></a>
## 教育

<a id="recipe-where-the-puddle-goes"></a>
### 水たまりはどこへ

`plus` · `longanhuan_v3.1` · `Chinese`

[台本ファイル](data/prompts/where-the-puddle-goes.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
雨停以后，地上的水坑越来越小。水去哪儿了呢？有一部分变成了看不见的水蒸气，跑进了空气里。
```

**読み方の指示**

```text
像蹲在水坑旁和小朋友聊天。问完停两拍。说到‘水蒸气’时放慢，让后面那句话接得轻松。
```

</details>

<a id="recipe-pizza-fractions"></a>
### ピザで学ぶ分数

`flash` · `Brian_v3.1` · `English`

[台本ファイル](data/prompts/pizza-fractions.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Cut a pizza into four equal slices. If you take one, you have one fourth. If a friend takes two of the slices, what fraction of the whole pizza did they take?
```

**読み方の指示**

```text
Teach with a relaxed classroom voice. Give ‘equal’ a light stress, wait after ‘one fourth’, then end the question slowly enough for a learner to hold it in mind.
```

</details>

<a id="recipe-four-seasons"></a>
### 季節が変わるわけ

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[台本ファイル](data/prompts/four-seasons.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
지구는 살짝 기울어진 채 태양 주위를 돌아요. 그래서 같은 곳에서도 여름에는 햇빛이 더 곧게 내리쬐고, 겨울에는 더 비스듬히 비쳐요.
```

**読み方の指示**

```text
Teach one clear idea per sentence. Keep the opening even, then make the contrast between the two seasons audible through matching pauses.
```

</details>

<a id="recipe-moon-shape"></a>
### 月の形が変わって見えるわけ

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[台本ファイル](data/prompts/moon-shape.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Às vezes, a Lua parece uma fatia fina. Em outras noites, parece um disco inteiro. Ela continua com a mesma forma. O que muda é a parte iluminada que conseguimos ver.
```

**読み方の指示**

```text
Give the two shapes distinct little rises in pitch. Pause before the explanation. Slow slightly on the last sentence so the contrast is easy to follow.
```

</details>

<a id="social-video"></a>
## SNS 動画のナレーション

<a id="recipe-clay-before-and-after"></a>
### 土がカップになるまで

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[台本ファイル](data/prompts/clay-before-and-after.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
ただの土のかたまりが、コーヒーカップになるまで。形を作ったら、ひと晩休ませます。翌朝、底を削ると、ようやくカップらしくなってきました。
```

**読み方の指示**

```text
Make the first line a quick hook. Give the overnight pause real space. Let the last clause open up like a reveal timed to the finished cup.
```

</details>

<a id="recipe-clear-a-corner"></a>
### 部屋の一角を片づける

`flash` · `Luna_v3.1` · `English`

[台本ファイル](data/prompts/clear-a-corner.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
This used to be where everything went when it had nowhere else to go. I moved the chair, gave the lamp a spot, and left the rest empty. Now it’s where I sit after dinner.
```

**読み方の指示**

```text
Open like a candid confession. Give the three changes distinct beats for jump cuts, then take the last sentence down to an easy, satisfied close.
```

</details>

<a id="recipe-little-kitchen-hack"></a>
### 滑るまな板

`flash` · `longanhuan_v3.1` · `Chinese`

[台本ファイル](data/prompts/little-kitchen-hack.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
案板一推就跑？垫一张打湿拧干的厨房纸。现在再切，一点都不滑。
```

**読み方の指示**

```text
第一句干脆抓人，动作交代清楚，‘现在再切’后留半拍给画面，最后像亲手验证过一样落下来。
```

</details>

<a id="recipe-same-street-new-light"></a>
### 同じ通り、違う光

`flash` · `Ava_v3.1` · `English`

[台本ファイル](data/prompts/same-street-new-light.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
Same street, twenty minutes later. The shop clocks haven’t moved much, but the whole block has turned gold. Wait for the bus to pass. There it is.
```

**読み方の指示**

```text
Start with fast observational energy. Slow down on the light change, hold a beat for the passing bus, then let the last three words slip out quietly.
```

</details>

<a id="emotion-control"></a>
## 感情表現

<a id="recipe-serious-then-excited"></a>
### 真剣な声から弾んだ声へ

`flash` · `longanhuan_v3.1` · `Chinese`

[台本ファイル](data/prompts/serious-then-excited.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · 公開例 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

**QwenCloud のインライン感情タグは fal では未検証です。**

<details>
<summary>レシピをコピー</summary>

**台本**

```text
[serious]请注意安全事项。[excited]好了，现在让我们开始吧！
```

**読み方の指示**

`instruction` は空欄のままにします。

</details>

<a id="recipe-the-call-came-through"></a>
### 待っていた電話が来た

`plus` · `longanlingxin_v3.1` · `English`

[台本ファイル](data/prompts/the-call-came-through.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
I just heard back. They found the dog. He was asleep in the laundry room the whole time.
```

**読み方の指示**

```text
Begin breathless but quiet. After ‘found the dog’, release the tension in a small exhale. Let the detail about the laundry room bring out a real smile.
```

</details>

<a id="recipe-last-light-in-the-window"></a>
### 窓辺の最後の灯り

`plus` · `longanfengyue_v3.1` · `Chinese`

[台本ファイル](data/prompts/last-light-in-the-window.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
她走以后，我还是会把窗边那盏灯留到很晚。昨夜忘了开，走到楼下才发现，原来那个窗口也会暗。
```

**読み方の指示**

```text
情绪克制，像说给自己听。第一句平稳，第二句在‘才发现’后留一小段空白，把最后两个字轻轻放下。
```

</details>

<a id="recipe-wonder-under-your-breath"></a>
### 思わず漏れる驚き

`flash` · `Luca_v3.1` · `English`

[台本ファイル](data/prompts/wonder-under-your-breath.txt) · **[Freebeat の Qwen 3 TTS で音声を生成する（登録で無料クレジット）→][freebeat]** <!-- freebeat --> · Freebeat オリジナルレシピ · Freebeat · 参照ドキュメント（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>レシピをコピー</summary>

**台本**

```text
I thought it was a reflection. Then the lights blinked, one after another, all the way across the water. Someone on the other shore was answering us.
```

**読み方の指示**

```text
Start skeptical and subdued. Give ‘one after another’ the growing momentum of a discovery. End with quiet awe, as if saying it any louder might break the moment.
```

</details>

<a id="install-as-a-skill"></a>
## スキルとしてインストール

[スキルとしてインストール](SKILL.md) · [JSON カタログ](data/prompts.json)

Claude Code や Codex から利用できます。今すぐワンクリックで試すなら：**[Freebeat で Qwen 3 TTS を無料で試す（登録で無料クレジット） →][freebeat]**（Qwen Audio 3.1 TTS は近日登場）。

スターを付けて、あとで見つけやすく。

[freebeat]: https://freebeat.ai/music-generator/qwen-audio-3.1-tts
