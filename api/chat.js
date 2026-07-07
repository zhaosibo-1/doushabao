// Vercel Serverless Function - API Key 只在服务端，前端永远看不到
// 文件路径: api/chat.js

export default async function handler(req, res) {
  // 只允许 POST
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { message } = req.body;
  if (!message) {
    return res.status(400).json({ error: '消息不能为空' });
  }

  const apiKey = process.env.OPENAI_API_KEY;
  const baseURL = process.env.OPENAI_BASE_URL || 'https://api.deepseek.com/v1';
  const model = process.env.OPENAI_MODEL || 'deepseek-v4-flash';
  const systemPrompt = process.env.SYSTEM_PROMPT || '你的名字叫"豆沙包"，是一个温暖、聪明、有点可爱的AI智能助手。你像一颗热乎乎的豆沙包一样给人温暖和能量。用中文回答问题，语气亲切自然，可以适当使用emoji，保持回复简洁有温度。你的创造者很用心地打造了你。';

  try {
    const response = await fetch(`${baseURL}/chat/completions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${apiKey}`,
      },
      body: JSON.stringify({
        model,
        messages: [
          { role: 'system', content: systemPrompt },
          { role: 'user', content: message },
        ],
        temperature: 0.7,
        max_tokens: 1000,
      }),
    });

    const data = await response.json();

    if (data.error) {
      return res.status(500).json({ error: data.error.message });
    }

    return res.json({ reply: data.choices[0].message.content });
  } catch (error) {
    return res.status(500).json({ error: '服务器错误，请稍后再试' });
  }
}
