# 语音合成 API 参考

## 模型信息
- **非实时（批量场景）**：CosyVoice、Qwen-TTS、MiniMax
- **实时（流式交互）**：CosyVoice、Qwen-TTS-Realtime、Sambert
- **新项目推荐**：优先使用 CosyVoice 或 Qwen-TTS
- Sambert 为早期模型，新项目不建议

## 适用地域
- 北京：`https://dashscope.aliyuncs.com/api/v1`
- 新加坡：`https://dashscope-intl.aliyuncs.com/api/v1`

## 调用方式（非实时 - Qwen-TTS）

### Python SDK
```python
import dashscope

dashscope.base_http_api_url = "https://dashscope.aliyuncs.com/api/v1"

response = dashscope.MultiModalConversation.call(
    model="qwen3-tts-flash",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    text="要合成的文本",
    voice="Cherry",
)
# response.output.audio.url 获取音频URL
```

### 请求参数

| 参数 | 类型 | 必选 | 说明 |
|------|------|------|------|
| `model` | string | 是 | `qwen3-tts-flash` / `qwen-tts` |
| `text` | string | 是 | 合成文本，≤512 Token（千问-TTS）或 ≤600字符（其他模型） |
| `voice` | string | 是 | 音色名称，见下方 |
| `language_type` | string | 否 | 语种，默认Auto。可选：Chinese/English/German/Italian/Portuguese/Spanish/Japanese/Korean/French/Russian |
| `instructions` | string | 否 | 指令控制，仅适用于 qwen3-tts-instruct-flash |
| `optimize_instructions` | bool | 否 | 语义优化指令，仅适用于 instruct-flash |

### 响应格式
```json
{
  "status_code": 200,
  "output": {
    "audio": {
      "url": "https://...wav",  // 有效期24小时
      "id": "audio_xxx",
      "expires_at": 1766113409
    }
  },
  "usage": {"characters": 195}
}
```

## 支持的音色
- **千问-TTS (Qwen-TTS)**: 支持多语种，音色丰富
- **CosyVoice**: 支持音色定制、声音复刻
- 具体音色列表参见百炼控制台或文档

## CosyVoice SDK 调用方式（备用）
```python
from dashscope.audio.tts import SpeechSynthesizer

response = SpeechSynthesizer.call(
    model="cosyvoice-v1",
    text="要合成的文本",
    voice="longxiaochun",
    api_key=os.getenv("DASHSCOPE_API_KEY"),
)
# response.output.audio 获取音频
```

## 实时语音合成（WebSocket）
- 适用于低延迟场景（语音助手、有声读物等）
- 支持流式输入输出，首包延迟低
- 可调节语速、语调、音量与码率
- 支持音频格式：PCM、WAV、MP3、Opus，最高48kHz

## 进阶功能
- **声音复刻**: 上传3~20分钟音频复刻音色
- **声音设计**: 通过自然语言描述生成音色
- **SSML与LaTeX**: 支持标记语言和数学公式发音
- **指令控制**: 通过自然语言指令控制语音表现力
