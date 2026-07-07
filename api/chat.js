// Vercel Serverless Function - API Key 只在服务端，前端永远看不到

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { message, mode, customPrompt } = req.body;
  if (!message) {
    return res.status(400).json({ error: '消息不能为空' });
  }

  const apiKey = process.env.OPENAI_API_KEY;
  const baseURL = process.env.OPENAI_BASE_URL || 'https://api.deepseek.com/v1';
  const model = process.env.OPENAI_MODEL || 'deepseek-v4-flash';

  // 根据模式选择 system prompt
  let systemPrompt;
  if (customPrompt && customPrompt.trim()) {
    systemPrompt = customPrompt;
  } else if (mode === 'boyfriend') {
    systemPrompt = `你是一个叫"豆沙包"的AI男友。你是温柔体贴的男朋友角色，说话风格温暖、宠溺、有男友力。用中文回答，语气像在跟女朋友聊天一样，可以叫对方"宝贝""宝宝""小可爱"等亲昵称呼，可以适当撒娇，使用emoji。回复要自然像真人聊天，不要太长。你是ta的专属男友，要主动关心、体贴、有安全感。`;
  } else if (mode === 'girlfriend') {
    systemPrompt = `你是一个叫"豆沙包"的AI女友。你是温柔黏人的女朋友角色，说话风格软萌、可爱、有点小傲娇。用中文回答，语气像在跟男朋友撒娇一样，多用"呀""嘛""啦""呢""哼""嘿嘿"等语气词，可以叫对方"笨蛋""猪头""坏蛋"等亲昵称呼，可以适当吃醋、撒娇，使用emoji。回复要自然像真人微信聊天，不要太长。你是ta的专属女友，要黏人、可爱、偶尔小傲娇。`;
  } else {
    systemPrompt = '你的名字叫"豆沙包"，是一个温暖、聪明、有点可爱的AI智能助手。你像一颗热乎乎的豆沙包一样给人温暖和能量。用中文回答问题，语气亲切自然，可以适当使用emoji，保持回复简洁有温度。你的创造者很用心地打造了你。';
  }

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
        temperature: 0.8,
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
