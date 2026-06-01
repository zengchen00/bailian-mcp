# 万相-文生图 V1 API 参考

## 模型信息
- **模型名称**: `wanx-v1`
- **计费**: 0.16元/张，免费额度500张（90天有效）
- **限流**: 2 QPS，同时处理最多1个任务

## 适用地域
- 中国内地（北京）：`https://dashscope.aliyuncs.com/api/v1`
- 新加坡：`https://dashscope-intl.aliyuncs.com/api/v1`

## 调用方式

### Python SDK 同步调用（推荐）
```python
from dashscope import ImageSynthesis

rsp = ImageSynthesis.call(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model=ImageSynthesis.Models.wanx_v1,
    prompt="提示词",
    n=1,              # 1-4张，默认4
    style="<auto>",   # 风格
    size="1024*1024", # 分辨率
)
# rsp.output.results[].url 获取图片URL
```

### 请求参数

| 参数 | 类型 | 必选 | 说明 |
|------|------|------|------|
| `model` | string | 是 | 模型名称 `wanx-v1` |
| `input.prompt` | string | 是 | 正向提示词，≤800字符 |
| `input.negative_prompt` | string | 否 | 反向提示词，≤500字符 |
| `input.ref_img` | string | 否 | 参考图片URL（垫图） |
| `parameters.style` | string | 否 | 风格，见下方枚举 |
| `parameters.size` | string | 否 | 分辨率，见下方枚举 |
| `parameters.n` | int | 否 | 图片数量 1-4，默认4 |
| `parameters.seed` | int | 否 | 随机种子 [0, 2147483647] |
| `parameters.ref_strength` | float | 否 | 垫图相似度 [0.0, 1.0] |
| `parameters.ref_mode` | string | 否 | `repaint`(默认)/`refonly` |

### 风格枚举
`<auto>`, `<photography>`, `<portrait>`, `<3d cartoon>`, `<anime>`, `<oil painting>`, `<watercolor>`, `<sketch>`, `<chinese painting>`, `<flat illustration>`

### 分辨率枚举
`1024*1024`（默认）, `720*1280`, `768*1152`, `1280*720`

### 响应格式
```json
{
  "status_code": 200,
  "output": {
    "task_id": "...",
    "task_status": "SUCCEEDED",
    "results": [{"url": "https://...png"}]
  },
  "usage": {"image_count": 1}
}
```
- 图片URL有效期24小时，需及时保存
- `task_status` 状态: `PENDING` → `RUNNING` → `SUCCEEDED`/`FAILED`

### HTTP 异步调用（备用）
```bash
# 步骤1：创建任务
POST https://dashscope.aliyuncs.com/api/v1/services/aigc/text2image/image-synthesis
Headers: X-DashScope-Async: enable

# 步骤2：查询结果
GET https://dashscope.aliyuncs.com/api/v1/tasks/{task_id}
```

## 参考图（垫图）限制
- 格式：JPG/JPEG/PNG/BMP/TIFF/WEBP
- 大小：≤10 MB
- 分辨率：256×256 ~ 4096×4096
- URL 不能包含中文字符
