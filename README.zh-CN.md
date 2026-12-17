[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Português](README.pt.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# Qwen Audio 3.1 TTS 配方库

**[在 Freebeat 免费试用 Qwen 3 TTS — 注册领免费额度，免代码一键生成 →][freebeat]** <!-- freebeat -->

36 条免费 Qwen Audio 3.1 TTS Plus 和 Flash 配方，其中 31 条由 Freebeat 原创，5 条来自已发布的示例。选一段台词，[现在就用 Freebeat 的 Qwen 3 TTS 生成语音][freebeat]。要使用配方指定的 3.1 声音和语言，可将参数填入 fal。两个版本都于 2026 年 12 月 8 日上线 fal。

立刻在 Freebeat 免费生成 Qwen 3 TTS 语音——注册领免费额度，一键出声，无需写代码或配 API Key。Qwen Audio 3.1 TTS 即将登陆 Freebeat。

| Freebeat 一键工具（现已上线） | 这份 README（3.1 API 参数） |
| --- | --- |
| [在 Freebeat 免费开始 →][freebeat] 注册领免费额度，粘贴台词、选 Qwen 3 TTS 声音、一键生成，无需写代码。 | 浏览、收藏并复制 fal 上的 3.1 参数。 |

## 选择版本

[在 Freebeat 免费试用 Qwen 3 TTS（免代码，3.1 即将上线）][freebeat]

- **[Plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus)** · 4 个系统声音 · $0.03 每 1,000 个输入字符
- **[Flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash)** · 84 个系统声音 · $0.23 每百万输入 token，另加每百万输出 token $1.87

Qwen Audio 3.1 TTS 支持 38 种语言。两个版本均输出 24 kHz 单声道 WAV，时长由台词决定。`text` 为 1–20,000 字符，可选的 `instruction` 最长 1,000 字符。语言或方言填在 `language`，表演要求填在 `instruction`。

[Plus API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api) · [Flash API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api) · [官方声音表](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

## 浏览配方

- [旁白与有声书](#narration) (4)
- [广告与推广](#ads) (4)
- [播客](#podcast) (4)
- [角色配音](#character) (4)
- [方言与多语种](#dialect-multilingual) (4)
- [客服](#customer-service) (4)
- [教育](#education) (4)
- [短视频旁白](#social-video) (4)
- [情绪控制](#emotion-control) (4)
- [安装技能](#install-as-a-skill)

官方示例保留原台词，参数已按 fal 的格式填写。Freebeat 原创配方注明了官方声音表或 API 文档。各语言版保留相同的台词和表演指令。

<a id="narration"></a>
## 旁白与有声书

<a id="recipe-the-night-train"></a>
### 夜行列车

`plus` · `xunanchuan_v3.1` · `English`

[台词文件](data/prompts/the-night-train.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.
```

**表演指令**

```text
Read like the opening of a quiet mystery. Leave a full breath after Mara's name and slow down as the lights go out. Keep the last clause intimate and matter-of-fact.
```

</details>

<a id="recipe-the-letter-in-the-drawer"></a>
### 抽屉里的信

`plus` · `longanlingxin_v3.1` · `Chinese`

[台词文件](data/prompts/the-letter-in-the-drawer.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
搬家那天，我在抽屉最里面摸到一封信。纸已经发黄，信封上却还是我小时候的字。那时候我以为，只要写下地址，就一定会有人回信。
```

**表演指令**

```text
像在讲一件记了很多年的小事。第一句平稳，发现笔迹时轻轻停一下。最后一句保留小时候的笃定，声音慢慢收住。
```

</details>

<a id="recipe-the-tide-goes-out"></a>
### 退潮的时候

`plus` · `longanhuan_v3.1` · `English`

[台词文件](data/prompts/the-tide-goes-out.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
At low tide, the pools stay warm long after the sea has pulled away. Kneel beside one and wait. The longer your shadow holds still, the more of the little world below it begins to move.
```

**表演指令**

```text
Begin at an unhurried documentary pace. Give the short second sentence a beat of silence, then make the last sentence sound like a small discovery.
```

</details>

<a id="recipe-rain-on-the-roof"></a>
### 雨打屋顶

`flash` · `Beth_v3.1` · `English`

[台词文件](data/prompts/rain-on-the-roof.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
It rained all night. By breakfast, every leaf in the courtyard had turned its bright side up, and the neighbor had set an empty mug on the step to catch the last few drops.
```

**表演指令**

```text
Read softly at an even pace. Give the first sentence room, then carry the rest on a single easy arc. Land gently on the last three words.
```

</details>

<a id="ads"></a>
## 广告与推广

<a id="recipe-first-loaf"></a>
### 今天第一炉面包

`plus` · `longanfengyue_v3.1` · `Chinese`

[台词文件](data/prompts/first-loaf.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
街角那盏灯亮了，第一炉面包也刚出炉。路过就进来坐坐。给今天留五分钟，给自己留一块热乎的。
```

**表演指令**

```text
用门店刚开门时招呼熟客的语气。第一句说出刚出炉的温度，第二句像邀请，末句慢一点，把两处‘留’说清楚。
```

</details>

<a id="recipe-coffee-before-the-noise"></a>
### 喧闹前的一杯咖啡

`flash` · `Emily_v3.1` · `English`

[台词文件](data/prompts/coffee-before-the-noise.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Before the messages and the meetings, there’s this. Fresh coffee, a warm mug, and one minute to yourself. Make that minute count.
```

**表演指令**

```text
Open close to the mic and pause after ‘this’. Let the middle sentence feel like three small luxuries. Land the final line with a warm smile.
```

</details>

<a id="recipe-bike-in-the-city"></a>
### 骑车穿过城市

`flash` · `qwen-audio-3.1-tts-flash-brisa_es_mx` · `Spanish`

[台词文件](data/prompts/bike-in-the-city.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
¿Otra vez el tráfico? Deja el coche en casa. Con una bici ligera, el camino al trabajo también puede ser tu parte favorita del día.
```

**表演指令**

```text
Sound like a friend who has found a better commute. Make the opening question dry, take a short beat, then brighten naturally through the last sentence.
```

</details>

<a id="recipe-weekend-trail"></a>
### 周末走山路

`flash` · `qwen-audio-3.1-tts-flash-aube_fr` · `French`

[台词文件](data/prompts/weekend-trail.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
Samedi matin, laissez le bruit de la ville derrière vous. Glissez une gourde dans votre sac et suivez le sentier jusqu’au lac. Le week-end commence ici.
```

**表演指令**

```text
Start with the pleasure of leaving town, pick up slightly on the two actions and settle into a confident, easy close.
```

</details>

<a id="podcast"></a>
## 播客

<a id="recipe-fal-welcome-plus"></a>
### fal 开场白 · Plus

`plus` · `longanhuan_v3.1` · `English`

[台词文件](data/prompts/fal-welcome-plus.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · 官方示例 · fal · [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/examples) · [播放官方 WAV](https://v3b.fal.media/files/b/0ab58837/b2-JgmhjjH-su-BqIDCr-_bagupN8J.wav)

<details>
<summary>复制配方</summary>

**台词**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**表演指令**

`instruction` 留空。

</details>

<a id="recipe-fal-welcome-flash"></a>
### fal 开场白 · Flash

`flash` · `longanhuan_v3.1` · `English`

[台词文件](data/prompts/fal-welcome-flash.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · 官方示例 · fal · [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/examples) · [播放官方 WAV](https://v3b.fal.media/files/b/0ab5882f/-bgIuJisJwl_f0RDzG1z2_6jbHmoIb.wav)

<details>
<summary>复制配方</summary>

**台词**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**表演指令**

`instruction` 留空。

</details>

<a id="recipe-the-first-good-question"></a>
### 访谈的第一个好问题

`flash` · `Eric_v3.1` · `English`

[台词文件](data/prompts/the-first-good-question.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Today we’re talking to a street photographer who took the same walk every morning for ten years. I want to start with the very first day. What made you turn left?
```

**表演指令**

```text
Sound like a host who knows the guest well. Move briskly through the introduction, pause before the question and leave the ending open for an answer.
```

</details>

<a id="recipe-hidden-kitchen-radio"></a>
### 厨房里的收音机

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[台词文件](data/prompts/hidden-kitchen-radio.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
Hoje, a nossa história começa num rádio de cozinha. Toda manhã, às seis, ele anunciava a previsão do tempo. Numa terça-feira, alguém do outro lado pediu ajuda.
```

**表演指令**

```text
Give the first two sentences the rhythm of a familiar morning. Pause before the day of the week, then deliver the last clause with quiet urgency.
```

</details>

<a id="character"></a>
## 角色配音

<a id="recipe-keeper-of-the-map"></a>
### 守地图的人

`plus` · `xunanchuan_v3.1` · `Chinese`

[台词文件](data/prompts/keeper-of-the-map.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
这张地图只画了回去的路。你要往前走，就得自己记住每一个转弯。拿着吧，我已经记得够多了。
```

**表演指令**

```text
老人说话简短，平静，有分量。第二句像认真交代一件要紧事，‘拿着吧’停一下再往下说，尾句带一点笑意。
```

</details>

<a id="recipe-robot-with-a-plant"></a>
### 机器人发现一株植物

`flash` · `Andy_v3.1` · `English`

[台词文件](data/prompts/robot-with-a-plant.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Unidentified object. Green. Damp. Requesting instructions. Oh. You call it a leaf. May I keep it?
```

**表演指令**

```text
Start clipped and precise, with separate beats for the observations. Let ‘Oh’ be the first hint of wonder, then ask the last question with hesitant warmth.
```

</details>

<a id="recipe-ghosts-work-nights"></a>
### 鬼也得上夜班

`flash` · `Donna_v3.1` · `English`

[台词文件](data/prompts/ghosts-work-nights.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Yes, I can walk through walls. No, that doesn’t mean I can find your keys. I’m dead, Martin. I’m not organized.
```

**表演指令**

```text
Play an exhausted roommate. Keep the first two lines flat and patient. Pause after Martin's name and let the last sentence land with dry certainty.
```

</details>

<a id="recipe-last-gate"></a>
### 最后一道门

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[台词文件](data/prompts/last-gate.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
門を閉めるのは、月が屋根の向こうに隠れてから。それまでは、誰が来ても名前を聞かないで。
```

**表演指令**

```text
Speak quietly as a gatekeeper giving precise orders. Give the first sentence a steady pace. Lower the voice on the final warning, without raising the tempo.
```

</details>

<a id="dialect-multilingual"></a>
## 方言与多语种

<a id="recipe-shanghainese-good-weather"></a>
### 用上海话聊好天气

`flash` · `longanlingxin_v3.1` · `Shanghainese`

[台词文件](data/prompts/shanghainese-good-weather.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · 官方示例 · QwenCloud · [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
侬好，今朝天气蛮好。
```

**表演指令**

`instruction` 留空。

</details>

<a id="recipe-cantonese-market-morning"></a>
### 街市的早晨

`flash` · `longanhuan_v3.1` · `Cantonese`

[台词文件](data/prompts/cantonese-market-morning.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
早晨呀！啱啱蒸好嘅蝦餃，仲熱㗎。你要唔要試一籠？
```

**表演指令**

```text
像街市早上见到熟客。打招呼利落，介绍点心时带笑，最后一句顺势问出口。
```

</details>

<a id="recipe-dutch-platform-change"></a>
### 乌得勒支列车换站台

`flash` · `qwen-audio-3.1-tts-flash-linde_nl` · `Other`

[台词文件](data/prompts/dutch-platform-change.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
De trein naar Utrecht vertrekt vandaag van spoor vier. Volg de borden naar het andere perron.
```

**表演指令**

```text
Use a clear public-announcement voice. Pause before the platform number, then slow down for the direction in the final sentence.
```

</details>

<a id="recipe-korean-museum-window"></a>
### 画廊里的窗

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[台词文件](data/prompts/korean-museum-window.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
그림 속 창문을 자세히 보세요. 창밖에는 비가 내리지만, 방 안의 화분에는 햇빛이 비치고 있어요. 화가는 왜 이렇게 그렸을까요?
```

**表演指令**

```text
Speak like a museum guide sharing one detail at a time. Leave room to look after the opening sentence, and finish the question with genuine curiosity.
```

</details>

<a id="customer-service"></a>
## 客服

<a id="recipe-qwencloud-welcome"></a>
### 欢迎来到 QwenCloud

`flash` · `longanhuan_v3.1` · `English`

[台词文件](data/prompts/qwencloud-welcome.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · 官方示例 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

<details>
<summary>复制配方</summary>

**台词**

```text
Hello, welcome to QwenCloud.
```

**表演指令**

`instruction` 留空。

</details>

<a id="recipe-reset-link"></a>
### 密码重置链接

`flash` · `Annie_v3.1` · `English`

[台词文件](data/prompts/reset-link.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
I’ve sent a new sign-in link to your email. Open the newest message and tap the button once. If it’s not there in a minute, I’ll help you check what happened.
```

**表演指令**

```text
Sound calm and helpful. Allow a beat after the first sentence. Make the two actions sound simple, then close with steady reassurance.
```

</details>

<a id="recipe-delayed-delivery"></a>
### 包裹配送进度

`flash` · `longanlingxin_v3.1` · `Chinese`

[台词文件](data/prompts/delayed-delivery.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
让您多等了一天，抱歉。包裹现在已经到了本地配送站。今天下午四点前，我会再给您一次更新。
```

**表演指令**

```text
先把道歉说完整，再清楚交代包裹到哪儿了。读到‘下午四点前’略放慢，最后一句语气笃定。
```

</details>

<a id="recipe-billing-check"></a>
### 核对一笔扣款

`flash` · `qwen-audio-3.1-tts-flash-lerche_de` · `German`

[台词文件](data/prompts/billing-check.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
Ich prüfe die Abbuchung für Sie. Halten Sie bitte das Datum und den Betrag bereit. Ihre Kartennummer brauche ich dafür nicht.
```

**表演指令**

```text
Use an even, considerate service tone. Give ‘Datum’ and ‘Betrag’ equal weight, then reassure the listener gently on the last line.
```

</details>

<a id="education"></a>
## 教育

<a id="recipe-where-the-puddle-goes"></a>
### 水坑去哪儿了

`plus` · `longanhuan_v3.1` · `Chinese`

[台词文件](data/prompts/where-the-puddle-goes.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
雨停以后，地上的水坑越来越小。水去哪儿了呢？有一部分变成了看不见的水蒸气，跑进了空气里。
```

**表演指令**

```text
像蹲在水坑旁和小朋友聊天。问完停两拍。说到‘水蒸气’时放慢，让后面那句话接得轻松。
```

</details>

<a id="recipe-pizza-fractions"></a>
### 用披萨学分数

`flash` · `Brian_v3.1` · `English`

[台词文件](data/prompts/pizza-fractions.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Cut a pizza into four equal slices. If you take one, you have one fourth. If a friend takes two of the slices, what fraction of the whole pizza did they take?
```

**表演指令**

```text
Teach with a relaxed classroom voice. Give ‘equal’ a light stress, wait after ‘one fourth’, then end the question slowly enough for a learner to hold it in mind.
```

</details>

<a id="recipe-four-seasons"></a>
### 为什么有四季

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[台词文件](data/prompts/four-seasons.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
지구는 살짝 기울어진 채 태양 주위를 돌아요. 그래서 같은 곳에서도 여름에는 햇빛이 더 곧게 내리쬐고, 겨울에는 더 비스듬히 비쳐요.
```

**表演指令**

```text
Teach one clear idea per sentence. Keep the opening even, then make the contrast between the two seasons audible through matching pauses.
```

</details>

<a id="recipe-moon-shape"></a>
### 月亮为什么会变样

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[台词文件](data/prompts/moon-shape.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
Às vezes, a Lua parece uma fatia fina. Em outras noites, parece um disco inteiro. Ela continua com a mesma forma. O que muda é a parte iluminada que conseguimos ver.
```

**表演指令**

```text
Give the two shapes distinct little rises in pitch. Pause before the explanation. Slow slightly on the last sentence so the contrast is easy to follow.
```

</details>

<a id="social-video"></a>
## 短视频旁白

<a id="recipe-clay-before-and-after"></a>
### 从泥巴到杯子

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[台词文件](data/prompts/clay-before-and-after.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（QwenCloud）： [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>复制配方</summary>

**台词**

```text
ただの土のかたまりが、コーヒーカップになるまで。形を作ったら、ひと晩休ませます。翌朝、底を削ると、ようやくカップらしくなってきました。
```

**表演指令**

```text
Make the first line a quick hook. Give the overnight pause real space. Let the last clause open up like a reveal timed to the finished cup.
```

</details>

<a id="recipe-clear-a-corner"></a>
### 收拾一个角落

`flash` · `Luna_v3.1` · `English`

[台词文件](data/prompts/clear-a-corner.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
This used to be where everything went when it had nowhere else to go. I moved the chair, gave the lamp a spot, and left the rest empty. Now it’s where I sit after dinner.
```

**表演指令**

```text
Open like a candid confession. Give the three changes distinct beats for jump cuts, then take the last sentence down to an easy, satisfied close.
```

</details>

<a id="recipe-little-kitchen-hack"></a>
### 老滑走的案板

`flash` · `longanhuan_v3.1` · `Chinese`

[台词文件](data/prompts/little-kitchen-hack.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
案板一推就跑？垫一张打湿拧干的厨房纸。现在再切，一点都不滑。
```

**表演指令**

```text
第一句干脆抓人，动作交代清楚，‘现在再切’后留半拍给画面，最后像亲手验证过一样落下来。
```

</details>

<a id="recipe-same-street-new-light"></a>
### 同一条街，不一样的光

`flash` · `Ava_v3.1` · `English`

[台词文件](data/prompts/same-street-new-light.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
Same street, twenty minutes later. The shop clocks haven’t moved much, but the whole block has turned gold. Wait for the bus to pass. There it is.
```

**表演指令**

```text
Start with fast observational energy. Slow down on the light change, hold a beat for the passing bus, then let the last three words slip out quietly.
```

</details>

<a id="emotion-control"></a>
## 情绪控制

<a id="recipe-serious-then-excited"></a>
### 从严肃到兴奋

`flash` · `longanhuan_v3.1` · `Chinese`

[台词文件](data/prompts/serious-then-excited.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · 官方示例 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

**QwenCloud 的行内情绪标签尚未在 fal 上测试。**

<details>
<summary>复制配方</summary>

**台词**

```text
[serious]请注意安全事项。[excited]好了，现在让我们开始吧！
```

**表演指令**

`instruction` 留空。

</details>

<a id="recipe-the-call-came-through"></a>
### 电话终于来了

`plus` · `longanlingxin_v3.1` · `English`

[台词文件](data/prompts/the-call-came-through.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
I just heard back. They found the dog. He was asleep in the laundry room the whole time.
```

**表演指令**

```text
Begin breathless but quiet. After ‘found the dog’, release the tension in a small exhale. Let the detail about the laundry room bring out a real smile.
```

</details>

<a id="recipe-last-light-in-the-window"></a>
### 窗口最后一盏灯

`plus` · `longanfengyue_v3.1` · `Chinese`

[台词文件](data/prompts/last-light-in-the-window.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>复制配方</summary>

**台词**

```text
她走以后，我还是会把窗边那盏灯留到很晚。昨夜忘了开，走到楼下才发现，原来那个窗口也会暗。
```

**表演指令**

```text
情绪克制，像说给自己听。第一句平稳，第二句在‘才发现’后留一小段空白，把最后两个字轻轻放下。
```

</details>

<a id="recipe-wonder-under-your-breath"></a>
### 低声惊叹

`flash` · `Luca_v3.1` · `English`

[台词文件](data/prompts/wonder-under-your-breath.txt) · **[用 Freebeat 的 Qwen 3 TTS 生成语音，注册领免费额度 →][freebeat]** <!-- freebeat --> · Freebeat 原创配方 · Freebeat · 参考文档（fal）： [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>复制配方</summary>

**台词**

```text
I thought it was a reflection. Then the lights blinked, one after another, all the way across the water. Someone on the other shore was answering us.
```

**表演指令**

```text
Start skeptical and subdued. Give ‘one after another’ the growing momentum of a discovery. End with quiet awe, as if saying it any louder might break the moment.
```

</details>

<a id="install-as-a-skill"></a>
## 安装技能

[安装技能](SKILL.md) · [JSON 配方库](data/prompts.json)

在 Claude Code 或 Codex 中调用这些配方，或立刻一键生成语音：**[在 Freebeat 免费试用 Qwen 3 TTS（注册领免费额度） →][freebeat]**（Qwen Audio 3.1 TTS 即将上线）。

给仓库加星，下次好找。

[freebeat]: https://freebeat.ai/music-generator/qwen-audio-3.1-tts
