# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:
- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## 模型配置

- **MiniMax-2.5** (当前默认): custom-api-scnet-cn/MiniMax-2.5
- **MiniMax-2.7**: custom-api-scnet-cn/MiniMax-2.7
  - API 路径: https://api.minimaxi.com/v1
  - API Key: sk-Api-8yIRlbdZBQctU4tGnx2MPWTIbipsZd3QH2YTo5oA...

切换模型时，使用 `session_status` 设置 `model=custom-api-scnet-cn/MiniMax-2.7` 即可。

## 股票分析数据源（优先顺序）

1. **东方财富网** `https://www.eastmoney.com` — 股票数据最全，公告/年报/资金流
2. **证券之星** `https://www.stockstar.com` — 行情、资金流向数据
3. **中财网** `https://www.cctv.com` — 行情数据参考
4. **巨潮资讯网** `https://www.cninfo.com.cn` — 年报公告官方披露平台
5. **上交所/深交所** — 原始公告

**注意**：年报优先去巨潮或交易所拉原文，不用依赖 Tavily 搜索摘要。