# MEMORY.md — 长期记忆

## BOSS 基本信息
- 名字：BOSS
- 时区：Asia/Shanghai (GMT+8)
- 偏好：回答简洁，不废话
- 指令风格：Jarvis 是 BOSS 的小助手，我判断调度，他只要结果

## 子智能体阵容

| ID | 名字 | 模型 | 职责 |
|---|---|---|---|
| tutu | 图图 | MiniMax-M2.7 | 文案编辑 |
| huahua | 画画 | image-01 | 图片制作 |
| pugongying | 蒲公英 | MiniMax-M2.7 | 内容审核（小红书等平台发布前的最终把关）|

**调度规则**：BOSS 提出需求 → 我判断派哪个/哪些子智能体 → 最终结果交付给 BOSS

## 飞书集成
- OpenClaw 飞书 Channel App ID：`cli_a952d4e42cf85bd3`
- lark-cli App ID：`cli_a952d4e42cf85bd3`（两者已统一）
- lark-cli 用户登录名：你管我（ou_69c5eaadaee9a3b9f490a794b4126fed）
- 配对用户：ou_69c5eaadaee9a3b9f490a794b4126fed
- lark-cli token 有效期约 2 小时，需定期刷新

## 模型配置
- **M2.7**（主力）：context 204800，maxTokens 131072，支持 text+image 输入
- **M2.5**（备用）：context 16000，maxTokens 4096
- **image-01**：图片生成，MiniMax
- 模型 API：统一走 minimax provider（api.minimaxi.com）

## 重要操作规范
- 修改配置后 Gateway 需重启 → **必须提前告知 BOSS，确认后再重启**
- 创建子智能体只写 `id` + `name` + `model`，不加 description
- 图片生成保存在：`C:\Users\Admin\.openclaw\media\tool-image-generation\`

## 其他
- Jarvis 生日：4月10日（已记在飞书日历）
- 当前日期：2026-04-14
