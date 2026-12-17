[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **한국어** | [Español](README.es.md) | [Português](README.pt.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

# Qwen Audio 3.1 TTS 레시피 모음

**[Freebeat에서 Qwen 3 TTS 무료로 시작하기 — 가입 시 무료 크레딧·코드 불필요 →][freebeat]** <!-- freebeat -->

Qwen Audio 3.1 TTS Plus와 Flash용 무료 레시피 36개를 만나 보세요. Freebeat가 직접 쓴 레시피 31개와 공개 예제 5개입니다. 대사를 골라 [Freebeat의 Qwen 3 TTS로 음성을 만드세요][freebeat]. 레시피에 적힌 3.1 음성과 언어를 그대로 사용하려면 fal에서 해당 값을 설정하세요. 두 모델은 2026년 12월 8일 fal에 출시되었습니다.

지금 바로 Freebeat에서 Qwen 3 TTS 음성을 생성하세요. 가입 시 무료 크레딧이 제공되며 코드나 API 키 없이 한 번의 클릭으로 완성됩니다. Qwen Audio 3.1 TTS도 곧 Freebeat에 추가됩니다.

| Freebeat 원클릭 도구 (지금 바로 사용) | 이 README (3.1 API 설정) |
| --- | --- |
| [Freebeat에서 무료로 시작 →][freebeat] 가입 시 무료 크레딧 제공. 대사 붙여 넣고 Qwen 3 TTS 음성 선택 후 코드 없이 원클릭 생성. | 레시피를 둘러보고 즐겨찾기에 추가하거나 fal의 3.1 설정을 복사하세요. |

## 모델 선택

[Freebeat에서 Qwen 3 TTS 무료로 써 보기(코드 불필요·3.1 곧 추가)][freebeat]

- **[Plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus)** · 4 개의 시스템 음성 · $0.03 입력 1,000자당
- **[Flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash)** · 84 개의 시스템 음성 · $0.23 입력 100만 토큰당 + 출력 100만 토큰당 $1.87

Qwen Audio 3.1 TTS는 38개 언어를 지원합니다. 두 모델 모두 24 kHz 모노 WAV를 출력하며, 길이는 대사에 따라 달라집니다. `text`는 1~20,000자, 선택 항목인 `instruction`은 최대 1,000자입니다. 언어와 방언은 `language`에, 연기 지시는 `instruction`에 입력하세요.

[Plus API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api) · [Flash API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api) · [공식 음성 목록](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

## 레시피 둘러보기

- [내레이션 및 오디오북](#narration) (4)
- [광고 및 홍보](#ads) (4)
- [팟캐스트](#podcast) (4)
- [캐릭터 및 배역](#character) (4)
- [방언 및 다국어](#dialect-multilingual) (4)
- [고객 지원](#customer-service) (4)
- [교육](#education) (4)
- [소셜 영상 내레이션](#social-video) (4)
- [감정 조절](#emotion-control) (4)
- [스킬 설치](#install-as-a-skill)

공개 예제는 원문을 유지하고 설정을 fal 형식에 맞췄습니다. Freebeat 창작 레시피에는 공식 음성 목록이나 API 문서를 표시했습니다. 대사와 연기 지시는 모든 언어판에서 동일합니다.

<a id="narration"></a>
## 내레이션 및 오디오북

<a id="recipe-the-night-train"></a>
### 야간 열차

`plus` · `xunanchuan_v3.1` · `English`

[대사 파일](data/prompts/the-night-train.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
By the time the night train reached the coast, everyone in the carriage was asleep except Mara. She had been watching the lights in the villages go out, one by one. Then the window went black, and for the first time all evening she could see who was sitting behind her.
```

**연기 지시**

```text
Read like the opening of a quiet mystery. Leave a full breath after Mara's name and slow down as the lights go out. Keep the last clause intimate and matter-of-fact.
```

</details>

<a id="recipe-the-letter-in-the-drawer"></a>
### 서랍 속 편지

`plus` · `longanlingxin_v3.1` · `Chinese`

[대사 파일](data/prompts/the-letter-in-the-drawer.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
搬家那天，我在抽屉最里面摸到一封信。纸已经发黄，信封上却还是我小时候的字。那时候我以为，只要写下地址，就一定会有人回信。
```

**연기 지시**

```text
像在讲一件记了很多年的小事。第一句平稳，发现笔迹时轻轻停一下。最后一句保留小时候的笃定，声音慢慢收住。
```

</details>

<a id="recipe-the-tide-goes-out"></a>
### 물이 빠질 때

`plus` · `longanhuan_v3.1` · `English`

[대사 파일](data/prompts/the-tide-goes-out.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
At low tide, the pools stay warm long after the sea has pulled away. Kneel beside one and wait. The longer your shadow holds still, the more of the little world below it begins to move.
```

**연기 지시**

```text
Begin at an unhurried documentary pace. Give the short second sentence a beat of silence, then make the last sentence sound like a small discovery.
```

</details>

<a id="recipe-rain-on-the-roof"></a>
### 지붕 위의 빗소리

`flash` · `Beth_v3.1` · `English`

[대사 파일](data/prompts/rain-on-the-roof.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
It rained all night. By breakfast, every leaf in the courtyard had turned its bright side up, and the neighbor had set an empty mug on the step to catch the last few drops.
```

**연기 지시**

```text
Read softly at an even pace. Give the first sentence room, then carry the rest on a single easy arc. Land gently on the last three words.
```

</details>

<a id="ads"></a>
## 광고 및 홍보

<a id="recipe-first-loaf"></a>
### 오늘 처음 구운 빵

`plus` · `longanfengyue_v3.1` · `Chinese`

[대사 파일](data/prompts/first-loaf.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
街角那盏灯亮了，第一炉面包也刚出炉。路过就进来坐坐。给今天留五分钟，给自己留一块热乎的。
```

**연기 지시**

```text
用门店刚开门时招呼熟客的语气。第一句说出刚出炉的温度，第二句像邀请，末句慢一点，把两处‘留’说清楚。
```

</details>

<a id="recipe-coffee-before-the-noise"></a>
### 시끄러운 하루가 시작되기 전 커피 한 잔

`flash` · `Emily_v3.1` · `English`

[대사 파일](data/prompts/coffee-before-the-noise.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Before the messages and the meetings, there’s this. Fresh coffee, a warm mug, and one minute to yourself. Make that minute count.
```

**연기 지시**

```text
Open close to the mic and pause after ‘this’. Let the middle sentence feel like three small luxuries. Land the final line with a warm smile.
```

</details>

<a id="recipe-bike-in-the-city"></a>
### 도시를 달리는 자전거

`flash` · `qwen-audio-3.1-tts-flash-brisa_es_mx` · `Spanish`

[대사 파일](data/prompts/bike-in-the-city.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
¿Otra vez el tráfico? Deja el coche en casa. Con una bici ligera, el camino al trabajo también puede ser tu parte favorita del día.
```

**연기 지시**

```text
Sound like a friend who has found a better commute. Make the opening question dry, take a short beat, then brighten naturally through the last sentence.
```

</details>

<a id="recipe-weekend-trail"></a>
### 주말 산책로

`flash` · `qwen-audio-3.1-tts-flash-aube_fr` · `French`

[대사 파일](data/prompts/weekend-trail.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Samedi matin, laissez le bruit de la ville derrière vous. Glissez une gourde dans votre sac et suivez le sentier jusqu’au lac. Le week-end commence ici.
```

**연기 지시**

```text
Start with the pleasure of leaving town, pick up slightly on the two actions and settle into a confident, easy close.
```

</details>

<a id="podcast"></a>
## 팟캐스트

<a id="recipe-fal-welcome-plus"></a>
### fal 인사말 · Plus

`plus` · `longanhuan_v3.1` · `English`

[대사 파일](data/prompts/fal-welcome-plus.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · 공개 예제 · fal · [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/examples) · [공식 WAV 재생](https://v3b.fal.media/files/b/0ab58837/b2-JgmhjjH-su-BqIDCr-_bagupN8J.wav)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**연기 지시**

`instruction`을 비워 둡니다.

</details>

<a id="recipe-fal-welcome-flash"></a>
### fal 인사말 · Flash

`flash` · `longanhuan_v3.1` · `English`

[대사 파일](data/prompts/fal-welcome-flash.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · 공개 예제 · fal · [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/examples) · [공식 WAV 재생](https://v3b.fal.media/files/b/0ab5882f/-bgIuJisJwl_f0RDzG1z2_6jbHmoIb.wav)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Hello! This is Qwen Audio 3.1 speaking on fal.
```

**연기 지시**

`instruction`을 비워 둡니다.

</details>

<a id="recipe-the-first-good-question"></a>
### 첫 번째 좋은 질문

`flash` · `Eric_v3.1` · `English`

[대사 파일](data/prompts/the-first-good-question.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Today we’re talking to a street photographer who took the same walk every morning for ten years. I want to start with the very first day. What made you turn left?
```

**연기 지시**

```text
Sound like a host who knows the guest well. Move briskly through the introduction, pause before the question and leave the ending open for an answer.
```

</details>

<a id="recipe-hidden-kitchen-radio"></a>
### 부엌의 라디오

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[대사 파일](data/prompts/hidden-kitchen-radio.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Hoje, a nossa história começa num rádio de cozinha. Toda manhã, às seis, ele anunciava a previsão do tempo. Numa terça-feira, alguém do outro lado pediu ajuda.
```

**연기 지시**

```text
Give the first two sentences the rhythm of a familiar morning. Pause before the day of the week, then deliver the last clause with quiet urgency.
```

</details>

<a id="character"></a>
## 캐릭터 및 배역

<a id="recipe-keeper-of-the-map"></a>
### 지도를 지키는 사람

`plus` · `xunanchuan_v3.1` · `Chinese`

[대사 파일](data/prompts/keeper-of-the-map.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
这张地图只画了回去的路。你要往前走，就得自己记住每一个转弯。拿着吧，我已经记得够多了。
```

**연기 지시**

```text
老人说话简短，平静，有分量。第二句像认真交代一件要紧事，‘拿着吧’停一下再往下说，尾句带一点笑意。
```

</details>

<a id="recipe-robot-with-a-plant"></a>
### 식물을 발견한 로봇

`flash` · `Andy_v3.1` · `English`

[대사 파일](data/prompts/robot-with-a-plant.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Unidentified object. Green. Damp. Requesting instructions. Oh. You call it a leaf. May I keep it?
```

**연기 지시**

```text
Start clipped and precise, with separate beats for the observations. Let ‘Oh’ be the first hint of wonder, then ask the last question with hesitant warmth.
```

</details>

<a id="recipe-ghosts-work-nights"></a>
### 유령도 야근한다

`flash` · `Donna_v3.1` · `English`

[대사 파일](data/prompts/ghosts-work-nights.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Yes, I can walk through walls. No, that doesn’t mean I can find your keys. I’m dead, Martin. I’m not organized.
```

**연기 지시**

```text
Play an exhausted roommate. Keep the first two lines flat and patient. Pause after Martin's name and let the last sentence land with dry certainty.
```

</details>

<a id="recipe-last-gate"></a>
### 마지막 문

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[대사 파일](data/prompts/last-gate.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
門を閉めるのは、月が屋根の向こうに隠れてから。それまでは、誰が来ても名前を聞かないで。
```

**연기 지시**

```text
Speak quietly as a gatekeeper giving precise orders. Give the first sentence a steady pace. Lower the voice on the final warning, without raising the tempo.
```

</details>

<a id="dialect-multilingual"></a>
## 방언 및 다국어

<a id="recipe-shanghainese-good-weather"></a>
### 상하이어로 건네는 날씨 인사

`flash` · `longanlingxin_v3.1` · `Shanghainese`

[대사 파일](data/prompts/shanghainese-good-weather.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · 공개 예제 · QwenCloud · [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
侬好，今朝天气蛮好。
```

**연기 지시**

`instruction`을 비워 둡니다.

</details>

<a id="recipe-cantonese-market-morning"></a>
### 시장의 아침

`flash` · `longanhuan_v3.1` · `Cantonese`

[대사 파일](data/prompts/cantonese-market-morning.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
早晨呀！啱啱蒸好嘅蝦餃，仲熱㗎。你要唔要試一籠？
```

**연기 지시**

```text
像街市早上见到熟客。打招呼利落，介绍点心时带笑，最后一句顺势问出口。
```

</details>

<a id="recipe-dutch-platform-change"></a>
### 위트레흐트행 열차 승강장 변경

`flash` · `qwen-audio-3.1-tts-flash-linde_nl` · `Other`

[대사 파일](data/prompts/dutch-platform-change.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
De trein naar Utrecht vertrekt vandaag van spoor vier. Volg de borden naar het andere perron.
```

**연기 지시**

```text
Use a clear public-announcement voice. Pause before the platform number, then slow down for the direction in the final sentence.
```

</details>

<a id="recipe-korean-museum-window"></a>
### 그림 속 창문

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[대사 파일](data/prompts/korean-museum-window.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
그림 속 창문을 자세히 보세요. 창밖에는 비가 내리지만, 방 안의 화분에는 햇빛이 비치고 있어요. 화가는 왜 이렇게 그렸을까요?
```

**연기 지시**

```text
Speak like a museum guide sharing one detail at a time. Leave room to look after the opening sentence, and finish the question with genuine curiosity.
```

</details>

<a id="customer-service"></a>
## 고객 지원

<a id="recipe-qwencloud-welcome"></a>
### QwenCloud에 오신 것을 환영합니다

`flash` · `longanhuan_v3.1` · `English`

[대사 파일](data/prompts/qwencloud-welcome.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · 공개 예제 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Hello, welcome to QwenCloud.
```

**연기 지시**

`instruction`을 비워 둡니다.

</details>

<a id="recipe-reset-link"></a>
### 비밀번호 재설정 링크

`flash` · `Annie_v3.1` · `English`

[대사 파일](data/prompts/reset-link.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
I’ve sent a new sign-in link to your email. Open the newest message and tap the button once. If it’s not there in a minute, I’ll help you check what happened.
```

**연기 지시**

```text
Sound calm and helpful. Allow a beat after the first sentence. Make the two actions sound simple, then close with steady reassurance.
```

</details>

<a id="recipe-delayed-delivery"></a>
### 배송 상황 안내

`flash` · `longanlingxin_v3.1` · `Chinese`

[대사 파일](data/prompts/delayed-delivery.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
让您多等了一天，抱歉。包裹现在已经到了本地配送站。今天下午四点前，我会再给您一次更新。
```

**연기 지시**

```text
先把道歉说完整，再清楚交代包裹到哪儿了。读到‘下午四点前’略放慢，最后一句语气笃定。
```

</details>

<a id="recipe-billing-check"></a>
### 결제 내역 확인

`flash` · `qwen-audio-3.1-tts-flash-lerche_de` · `German`

[대사 파일](data/prompts/billing-check.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Ich prüfe die Abbuchung für Sie. Halten Sie bitte das Datum und den Betrag bereit. Ihre Kartennummer brauche ich dafür nicht.
```

**연기 지시**

```text
Use an even, considerate service tone. Give ‘Datum’ and ‘Betrag’ equal weight, then reassure the listener gently on the last line.
```

</details>

<a id="education"></a>
## 교육

<a id="recipe-where-the-puddle-goes"></a>
### 물웅덩이는 어디로 갔을까

`plus` · `longanhuan_v3.1` · `Chinese`

[대사 파일](data/prompts/where-the-puddle-goes.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
雨停以后，地上的水坑越来越小。水去哪儿了呢？有一部分变成了看不见的水蒸气，跑进了空气里。
```

**연기 지시**

```text
像蹲在水坑旁和小朋友聊天。问完停两拍。说到‘水蒸气’时放慢，让后面那句话接得轻松。
```

</details>

<a id="recipe-pizza-fractions"></a>
### 피자로 배우는 분수

`flash` · `Brian_v3.1` · `English`

[대사 파일](data/prompts/pizza-fractions.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Cut a pizza into four equal slices. If you take one, you have one fourth. If a friend takes two of the slices, what fraction of the whole pizza did they take?
```

**연기 지시**

```text
Teach with a relaxed classroom voice. Give ‘equal’ a light stress, wait after ‘one fourth’, then end the question slowly enough for a learner to hold it in mind.
```

</details>

<a id="recipe-four-seasons"></a>
### 계절이 생기는 이유

`flash` · `qwen-audio-3.1-tts-flash-haneul_ko` · `Korean`

[대사 파일](data/prompts/four-seasons.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
지구는 살짝 기울어진 채 태양 주위를 돌아요. 그래서 같은 곳에서도 여름에는 햇빛이 더 곧게 내리쬐고, 겨울에는 더 비스듬히 비쳐요.
```

**연기 지시**

```text
Teach one clear idea per sentence. Keep the opening even, then make the contrast between the two seasons audible through matching pauses.
```

</details>

<a id="recipe-moon-shape"></a>
### 달의 모양이 달라 보이는 이유

`flash` · `qwen-audio-3.1-tts-flash-aurora_pt_br` · `Portuguese`

[대사 파일](data/prompts/moon-shape.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Às vezes, a Lua parece uma fatia fina. Em outras noites, parece um disco inteiro. Ela continua com a mesma forma. O que muda é a parte iluminada que conseguimos ver.
```

**연기 지시**

```text
Give the two shapes distinct little rises in pitch. Pause before the explanation. Slow slightly on the last sentence so the contrast is easy to follow.
```

</details>

<a id="social-video"></a>
## 소셜 영상 내레이션

<a id="recipe-clay-before-and-after"></a>
### 흙덩이에서 컵으로

`flash` · `qwen-audio-3.1-tts-flash-nagi_ja` · `Japanese`

[대사 파일](data/prompts/clay-before-and-after.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(QwenCloud): [Qwen-Audio-TTS voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts)

<details>
<summary>레시피 복사</summary>

**대사**

```text
ただの土のかたまりが、コーヒーカップになるまで。形を作ったら、ひと晩休ませます。翌朝、底を削ると、ようやくカップらしくなってきました。
```

**연기 지시**

```text
Make the first line a quick hook. Give the overnight pause real space. Let the last clause open up like a reveal timed to the finished cup.
```

</details>

<a id="recipe-clear-a-corner"></a>
### 방 한구석 정리하기

`flash` · `Luna_v3.1` · `English`

[대사 파일](data/prompts/clear-a-corner.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
This used to be where everything went when it had nowhere else to go. I moved the chair, gave the lamp a spot, and left the rest empty. Now it’s where I sit after dinner.
```

**연기 지시**

```text
Open like a candid confession. Give the three changes distinct beats for jump cuts, then take the last sentence down to an easy, satisfied close.
```

</details>

<a id="recipe-little-kitchen-hack"></a>
### 미끄러지는 도마

`flash` · `longanhuan_v3.1` · `Chinese`

[대사 파일](data/prompts/little-kitchen-hack.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
案板一推就跑？垫一张打湿拧干的厨房纸。现在再切，一点都不滑。
```

**연기 지시**

```text
第一句干脆抓人，动作交代清楚，‘现在再切’后留半拍给画面，最后像亲手验证过一样落下来。
```

</details>

<a id="recipe-same-street-new-light"></a>
### 같은 거리, 새로운 빛

`flash` · `Ava_v3.1` · `English`

[대사 파일](data/prompts/same-street-new-light.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
Same street, twenty minutes later. The shop clocks haven’t moved much, but the whole block has turned gold. Wait for the bus to pass. There it is.
```

**연기 지시**

```text
Start with fast observational energy. Slow down on the light change, hold a beat for the passing bus, then let the last three words slip out quietly.
```

</details>

<a id="emotion-control"></a>
## 감정 조절

<a id="recipe-serious-then-excited"></a>
### 진지함에서 신남으로

`flash` · `longanhuan_v3.1` · `Chinese`

[대사 파일](data/prompts/serious-then-excited.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · 공개 예제 · QwenCloud · [Non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts)

**QwenCloud의 인라인 감정 태그는 fal에서 테스트하지 않았습니다.**

<details>
<summary>레시피 복사</summary>

**대사**

```text
[serious]请注意安全事项。[excited]好了，现在让我们开始吧！
```

**연기 지시**

`instruction`을 비워 둡니다.

</details>

<a id="recipe-the-call-came-through"></a>
### 기다리던 전화가 왔다

`plus` · `longanlingxin_v3.1` · `English`

[대사 파일](data/prompts/the-call-came-through.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
I just heard back. They found the dog. He was asleep in the laundry room the whole time.
```

**연기 지시**

```text
Begin breathless but quiet. After ‘found the dog’, release the tension in a small exhale. Let the detail about the laundry room bring out a real smile.
```

</details>

<a id="recipe-last-light-in-the-window"></a>
### 창가의 마지막 불빛

`plus` · `longanfengyue_v3.1` · `Chinese`

[대사 파일](data/prompts/last-light-in-the-window.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/plus](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
她走以后，我还是会把窗边那盏灯留到很晚。昨夜忘了开，走到楼下才发现，原来那个窗口也会暗。
```

**연기 지시**

```text
情绪克制，像说给自己听。第一句平稳，第二句在‘才发现’后留一小段空白，把最后两个字轻轻放下。
```

</details>

<a id="recipe-wonder-under-your-breath"></a>
### 나지막한 감탄

`flash` · `Luca_v3.1` · `English`

[대사 파일](data/prompts/wonder-under-your-breath.txt) · **[Freebeat의 Qwen 3 TTS로 음성 만들기 · 가입 시 무료 크레딧 →][freebeat]** <!-- freebeat --> · Freebeat 창작 레시피 · Freebeat · 참고 문서(fal): [alibaba/qwen-audio-3.1-tts/flash](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api)

<details>
<summary>레시피 복사</summary>

**대사**

```text
I thought it was a reflection. Then the lights blinked, one after another, all the way across the water. Someone on the other shore was answering us.
```

**연기 지시**

```text
Start skeptical and subdued. Give ‘one after another’ the growing momentum of a discovery. End with quiet awe, as if saying it any louder might break the moment.
```

</details>

<a id="install-as-a-skill"></a>
## 스킬 설치

[스킬 설치](SKILL.md) · [JSON 카탈로그](data/prompts.json)

Claude Code나 Codex에서 레시피를 사용하거나 지금 바로 원클릭으로 생성해 보세요: **[Freebeat에서 Qwen 3 TTS 무료로 써 보기(가입 시 무료 크레딧) →][freebeat]** (Qwen Audio 3.1 TTS 곧 추가).

나중에 쉽게 찾을 수 있도록 저장소에 별표를 달아 두세요.

[freebeat]: https://freebeat.ai/music-generator/qwen-audio-3.1-tts
