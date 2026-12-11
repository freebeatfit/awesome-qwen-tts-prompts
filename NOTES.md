# Source and verification notes

| Recipe source | Published examples | Freebeat original recipes | Total |
| --- | ---: | ---: | ---: |
| [fal Plus API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/api) | 0 | 8 | 8 |
| [fal Flash API](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/api) | 0 | 12 | 12 |
| [QwenCloud voice list](https://docs.qwencloud.com/developer-guides/speech/voice-list/qwen-audio-tts) | 1 | 11 | 12 |
| [fal Plus examples](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus/examples) | 1 | 0 | 1 |
| [fal Flash examples](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash/examples) | 1 | 0 | 1 |
| [QwenCloud non-real-time speech synthesis](https://docs.qwencloud.com/developer-guides/speech/tts) | 2 | 0 | 2 |
| **Total** | **5** | **31** | **36** |

## Assumptions and editorial decisions

- Each category has four recipes. The catalog has nine Plus and 27 Flash recipes. For a Freebeat original recipe, the source documents the voice or how to direct it. Freebeat wrote the title, spoken text and delivery instruction. The title labels in the nine READMEs are translated. The spoken text, delivery instructions and exact API enum values stay fixed.
- The two fal example cards intentionally use the same line, voice and language so readers can compare the variants. Both linked WAVs come from the matching example page's recorded input and output. The example requests omit `instruction`.
- The QwenCloud welcome and Shanghainese examples keep their original words and system voices, with the language expressed using fal's enum. The published emotion-tag example keeps QwenCloud's original words and tags and uses the Flash default voice `longanhuan_v3.1`. The READMEs and catalog label the tags as untested on fal.
- The Dutch recipe uses `Other` and the documented Linde voice because fal does not expose a Dutch enum value. QwenCloud's voice list includes regional voice catalogs, so published voice choices are restricted to fal's schemas.
- Pricing and published dates are from the [fal Plus page](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/plus) and [fal Flash page](https://fal.ai/models/alibaba/qwen-audio-3.1-tts/flash). Both model pages expose a December 8, 2026 UTC publication timestamp. The [Plus schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=alibaba/qwen-audio-3.1-tts/plus) and [Flash schema](https://fal.ai/api/openapi/queue/openapi.json?endpoint_id=alibaba/qwen-audio-3.1-tts/flash) govern the recipe payloads. The script checks the exact enum spelling in instructions. Reviewing other ways an instruction can name a language remains an editorial check.
- The Freebeat CTAs link to the live Qwen 3 TTS tool. The README introduction explains that Qwen Audio 3.1 TTS is coming to Freebeat. To switch destinations, edit `freebeat_url` in [data/config.json](data/config.json) and run `python3 scripts/validate.py --refresh-freebeat-links` to update the READMEs and skill. Update the availability wording when 3.1 launches.
- The daily workflow follows the FLUX template's schedule and stages only the source verification cache. The cache records the HTTP status of each distinct recipe source, without a timestamp that would force daily commits. A failed source check exits non-zero and leaves the prior cache in place. The workflow was checked locally and will first run on GitHub after publication.
- The MIT license follows the FLUX template with Freebeat copyright. It covers repository code and Freebeat originals. The gallery links to third-party audio in place.

## Source access

- All six recipe source pages returned HTTP 200 with `curl --http1.1`. Both fal model pages, both OpenAPI documents and both official WAV URLs also returned HTTP 200.
- The initial fal Python client docs URL redirected to an HTTP 404. The [canonical fal Client Setup page](https://fal.ai/docs/documentation/model-apis/inference/client-setup) documents `fal-client`, `FAL_KEY` and `subscribe`.
- No first-party blog, GitHub or Hugging Face post specifically documenting these two 3.1 TTS variants was confirmed in the search. The older Qwen3-TTS project was excluded from the recipe sources.
