# 聊天机器人 - Vercel 部署版

基于 DeepSeek V4 Flash 的 AI 聊天机器人，API Key 安全存储在服务端，前端完全看不到。

## 一键部署到 Vercel

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/YOUR_USERNAME/chatbot-public)

### 手动部署步骤

1. **克隆/Fork 这个仓库到你的 GitHub**

2. **在 Vercel 导入项目**
   - 打开 [vercel.com](https://vercel.com)
   - 点击 "New Project"
   - 导入你的 GitHub 仓库
   - **重要：** 在 Environment Variables 中设置：
     - `OPENAI_API_KEY` = 你的 DeepSeek API Key
     - `OPENAI_BASE_URL` = `https://api.deepseek.com/v1`
     - `OPENAI_MODEL` = `deepseek-v4-flash`
   - 点击 Deploy

3. **完成！** 你会得到一个 `xxx.vercel.app` 域名

### API Key 安全说明

- API Key 只存储在 Vercel 服务端环境变量中
- 前端代码完全不包含任何密钥
- 所有 API 调用通过 `/api/chat` 后端代理
- 用户无法通过浏览器查看你的 API Key

### 本地开发

```bash
npm install -g vercel
vercel dev
```
