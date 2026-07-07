import os

# 新的 JS 代码（完整功能）
new_js = r'''
  <script>
    const API_URL = '/api/chat';

    const chatMessages = document.getElementById('chatMessages');
    const messageInput = document.getElementById('messageInput');
    const sendBtn = document.getElementById('sendBtn');
    const welcomePage = document.getElementById('welcomePage');
    const chatList = document.getElementById('chatList');
    const currentChatTitle = document.getElementById('currentChatTitle');
    const sidebar = document.getElementById('sidebar');
    const sidebarOverlay = document.getElementById('sidebarOverlay');
    const modeLabel = document.getElementById('modeLabel');

    let conversations = [];
    let currentConvId = null;
    let isProcessing = false;
    let currentMode = 'default';

    const defaultSettings = {
      mode: 'default',
      avatar: '',
      bgImage: '',
      customPrompt: '',
      boyfriendAvatar: '',
      girlfriendAvatar: '',
      defaultAvatar: ''
    };
    let settings = { ...defaultSettings };

    const avatarPresets = {
      boyfriend: [
        { name: '暖男1', url: 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=200&h=200&fit=crop&crop=face' },
        { name: '暖男2', url: 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=200&h=200&fit=crop&crop=face' },
        { name: '阳光', url: 'https://images.unsplash.com/photo-1492562080023-ab3db95bfbce?w=200&h=200&fit=crop&crop=face' },
        { name: '酷帅', url: 'https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?w=200&h=200&fit=crop&crop=face' },
        { name: '温柔', url: 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=200&h=200&fit=crop&crop=face' },
        { name: '文艺', url: 'https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?w=200&h=200&fit=crop&crop=face' },
      ],
      girlfriend: [
        { name: '甜美1', url: 'https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?w=200&h=200&fit=crop&crop=face' },
        { name: '甜美2', url: 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=200&h=200&fit=crop&crop=face' },
        { name: '可爱', url: 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=200&h=200&fit=crop&crop=face' },
        { name: '清纯', url: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&h=200&fit=crop&crop=face' },
        { name: '知性', url: 'https://images.unsplash.com/photo-1531746020798-e6953c6e8e04?w=200&h=200&fit=crop&crop=face' },
        { name: '温柔', url: 'https://images.unsplash.com/photo-1544005313-94ddf0286df2?w=200&h=200&fit=crop&crop=face' },
      ],
      default: [
        { name: '豆沙包', emoji: '\ud83e\uded8' },
        { name: '机器人', emoji: '\ud83e\udd16' },
        { name: '猫咪', emoji: '\ud83d\udc31' },
        { name: '狗狗', emoji: '\ud83d\udc36' },
        { name: '熊猫', emoji: '\ud83d\udc3c' },
        { name: '星星', emoji: '\u2b50' },
      ]
    };

    const bgPresets = [
      { name: '樱花', url: 'https://images.unsplash.com/photo-1522383225653-ed111181a951?w=800&q=80' },
      { name: '星空', url: 'https://images.unsplash.com/photo-1419242902214-272b3f66ee7a?w=800&q=80' },
      { name: '海滩', url: 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800&q=80' },
      { name: '森林', url: 'https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800&q=80' },
      { name: '城市', url: 'https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=800&q=80' },
      { name: '渐变粉', url: 'https://images.unsplash.com/photo-1557682250-33bd709cbe85?w=800&q=80' },
    ];

    const welcomeContent = {
      default: { title: '你好，我是豆沙包', subtitle: '你的 AI 智能助手，随时为你解答问题、聊天陪伴', placeholder: '和豆沙包说点什么...' },
      boyfriend: { title: '宝贝，想我了吗？', subtitle: '我是你的专属AI男友豆沙包，24小时在线陪你 \ud83d\udc99', placeholder: '跟男朋友说点什么...' },
      girlfriend: { title: '笨蛋，终于来找我了～', subtitle: '我是你的专属AI女友豆沙包，要好好宠我哦 \ud83d\udc97', placeholder: '跟女朋友说点什么...' },
    };

    // ====== 设置 ======
    function loadSettings() {
      try {
        const saved = localStorage.getItem('doushabao_settings');
        if (saved) settings = { ...defaultSettings, ...JSON.parse(saved) };
      } catch(e) { settings = { ...defaultSettings }; }
      currentMode = settings.mode || 'default';
      applySettings();
    }

    function saveSettingsToStorage() {
      localStorage.setItem('doushabao_settings', JSON.stringify(settings));
    }

    function applySettings() {
      // 模式标签
      document.querySelectorAll('.mode-tab').forEach(t => t.classList.remove('active'));
      const activeTab = document.querySelector(`.mode-tab[data-mode="${currentMode}"]`);
      if (activeTab) activeTab.classList.add('active');

      // 模式标签文字
      const labels = { default: 'AI 智能助手', boyfriend: 'AI 男友模式', girlfriend: 'AI 女友模式' };
      modeLabel.textContent = labels[currentMode] || labels.default;

      // 头像
      const avatarUrl = getCurrentAvatar();
      applyAvatar(avatarUrl);

      // 背景
      applyBg();

      // 欢迎页
      const wc = welcomeContent[currentMode] || welcomeContent.default;
      document.getElementById('welcomeTitle').textContent = wc.title;
      document.getElementById('welcomeSubtitle').textContent = wc.subtitle;
      messageInput.placeholder = wc.placeholder;
    }

    function getCurrentAvatar() {
      if (settings.avatar) return settings.avatar;
      if (currentMode === 'boyfriend' && settings.boyfriendAvatar) return settings.boyfriendAvatar;
      if (currentMode === 'girlfriend' && settings.girlfriendAvatar) return settings.girlfriendAvatar;
      if (currentMode === 'default' && settings.defaultAvatar) return settings.defaultAvatar;
      return '';
    }

    function applyAvatar(url) {
      const sidebarAv = document.getElementById('sidebarAvatar');
      const welcomeAv = document.getElementById('welcomeAvatar');
      if (url) {
        sidebarAv.innerHTML = `<img src="${url}" alt="avatar">`;
        welcomeAv.innerHTML = `<img src="${url}" alt="avatar">`;
      } else {
        sidebarAv.innerHTML = '\ud83e\uded8';
        welcomeAv.innerHTML = '\ud83e\uded8';
      }
    }

    function applyBg() {
      const bgUrl = settings.bgImage;
      if (bgUrl && bgUrl !== 'none') {
        document.body.style.setProperty('--bg-image', `url(${bgUrl})`);
        document.body.classList.add('has-bg');
      } else {
        document.body.style.setProperty('--bg-image', 'none');
        document.body.classList.remove('has-bg');
      }
    }

    function switchMode(mode) {
      currentMode = mode;
      settings.mode = mode;
      saveSettingsToStorage();
      applySettings();
    }

    function openSettings() {
      document.getElementById('settingsModal').classList.add('show');
      renderAvatarPresets();
      renderBgPresets();
      document.getElementById('customAvatarUrl').value = settings.avatar || '';
      document.getElementById('customBgUrl').value = (settings.bgImage && settings.bgImage !== 'none') ? settings.bgImage : '';
      document.getElementById('customPrompt').value = settings.customPrompt || '';
    }

    function closeSettings() {
      document.getElementById('settingsModal').classList.remove('show');
    }

    function renderAvatarPresets() {
      const container = document.getElementById('avatarPresets');
      container.innerHTML = '';
      const presets = avatarPresets[currentMode] || avatarPresets.default;
      const currentAv = getCurrentAvatar();

      presets.forEach((p, i) => {
        const div = document.createElement('div');
        div.className = 'avatar-preset';
        if (p.url) {
          div.innerHTML = `<img src="${p.url}" alt="${p.name}">`;
          if (currentAv === p.url) div.classList.add('selected');
          div.onclick = () => selectAvatar(p.url, div);
        } else {
          div.textContent = p.emoji;
          div.style.fontSize = '28px';
          div.style.display = 'flex';
          div.style.alignItems = 'center';
          div.style.justifyContent = 'center';
          div.style.background = 'linear-gradient(135deg, #E8A87C, #D4956B)';
          div.style.color = 'white';
          if (!currentAv) div.classList.add('selected');
          div.onclick = () => selectAvatar('', div);
        }
        container.appendChild(div);
      });
    }

    function selectAvatar(url, el) {
      document.querySelectorAll('#avatarPresets .avatar-preset').forEach(a => a.classList.remove('selected'));
      el.classList.add('selected');
      settings.avatar = url;
      // 同时保存到对应模式
      if (currentMode === 'boyfriend') settings.boyfriendAvatar = url;
      else if (currentMode === 'girlfriend') settings.girlfriendAvatar = url;
      else settings.defaultAvatar = url;
      document.getElementById('customAvatarUrl').value = url;
      applyAvatar(url);
    }

    function previewAvatar() {
      const url = document.getElementById('customAvatarUrl').value.trim();
      document.querySelectorAll('#avatarPresets .avatar-preset').forEach(a => a.classList.remove('selected'));
      settings.avatar = url;
      applyAvatar(url);
    }

    function renderBgPresets() {
      const container = document.getElementById('bgPresets');
      container.innerHTML = '<div class="bg-preset none" data-bg="none" onclick="selectBg(\'none\', this)">无</div>';
      const currentBg = settings.bgImage;

      bgPresets.forEach((bg, i) => {
        const div = document.createElement('div');
        div.className = 'bg-preset';
        div.style.backgroundImage = `url(${bg.url})`;
        div.setAttribute('data-bg', bg.url);
        if (currentBg === bg.url) div.classList.add('selected');
        div.onclick = () => selectBg(bg.url, div);
        container.appendChild(div);
      });

      if (!currentBg || currentBg === 'none') {
        container.querySelector('.bg-preset.none').classList.add('selected');
      }
    }

    function selectBg(url, el) {
      document.querySelectorAll('#bgPresets .bg-preset').forEach(b => b.classList.remove('selected'));
      el.classList.add('selected');
      settings.bgImage = url;
      document.getElementById('customBgUrl').value = url === 'none' ? '' : url;
      applyBg();
    }

    function previewBg() {
      const url = document.getElementById('customBgUrl').value.trim();
      document.querySelectorAll('#bgPresets .bg-preset').forEach(b => b.classList.remove('selected'));
      settings.bgImage = url || 'none';
      applyBg();
    }

    function saveSettings() {
      settings.customPrompt = document.getElementById('customPrompt').value.trim();
      const avUrl = document.getElementById('customAvatarUrl').value.trim();
      if (avUrl) settings.avatar = avUrl;
      const bgUrl = document.getElementById('customBgUrl').value.trim();
      if (bgUrl) settings.bgImage = bgUrl;
      saveSettingsToStorage();
      applySettings();
      closeSettings();
    }

    // 点击遮罩关闭
    document.getElementById('settingsModal').addEventListener('click', function(e) {
      if (e.target === this) closeSettings();
    });

    // ====== 对话管理 ======
    function loadConversations() {
      try {
        const saved = localStorage.getItem('doushabao_conversations');
        if (saved) conversations = JSON.parse(saved);
      } catch(e) { conversations = []; }
      if (conversations.length === 0) {
        newChat(false);
      } else {
        switchChat(conversations[0].id, false);
      }
      renderChatList();
    }

    function saveConversations() {
      localStorage.setItem('doushabao_conversations', JSON.stringify(conversations));
    }

    function newChat(switchTo = true) {
      const conv = {
        id: Date.now().toString(),
        title: '新对话',
        mode: currentMode,
        messages: [],
        createdAt: new Date().toISOString()
      };
      conversations.unshift(conv);
      saveConversations();
      renderChatList();
      if (switchTo) switchChat(conv.id, true);
    }

    function switchChat(id, focus = true) {
      currentConvId = id;
      const conv = conversations.find(c => c.id === id);
      if (!conv) return;

      currentChatTitle.textContent = conv.title;
      if (conv.mode && conv.mode !== currentMode) {
        switchMode(conv.mode);
      }

      chatMessages.innerHTML = '';
      welcomePage.style.display = 'none';

      if (conv.messages.length === 0) {
        chatMessages.appendChild(welcomePage);
        welcomePage.style.display = '';
      } else {
        conv.messages.forEach(m => {
          addMessageElement(m.content, m.role, false);
        });
      }

      renderChatList();
      scrollToBottom();
      if (focus) messageInput.focus();

      if (window.innerWidth <= 768) {
        sidebar.classList.remove('open');
        sidebarOverlay.classList.remove('show');
      }
    }

    function deleteCurrentChat() {
      if (conversations.length <= 1) {
        const conv = conversations.find(c => c.id === currentConvId);
        if (conv) {
          conv.messages = [];
          conv.title = '新对话';
          saveConversations();
          switchChat(currentConvId);
        }
        return;
      }
      conversations = conversations.filter(c => c.id !== currentConvId);
      saveConversations();
      renderChatList();
      switchChat(conversations[0].id);
    }

    function renderChatList() {
      chatList.innerHTML = '<div class="chat-list-title">最近对话</div>';
      conversations.forEach(conv => {
        const item = document.createElement('div');
        item.className = 'chat-item' + (conv.id === currentConvId ? ' active' : '');
        const modeIcons = { default: '\ud83d\udcac', boyfriend: '\ud83d\udc99', girlfriend: '\ud83d\udc97' };
        const icon = modeIcons[conv.mode] || '\ud83d\udcac';
        item.innerHTML = `<span class="chat-icon">${icon}</span>${escapeHtml(conv.title)}`;
        item.onclick = () => switchChat(conv.id);
        chatList.appendChild(item);
      });
    }

    function updateSendBtn() {
      sendBtn.classList.toggle('active', messageInput.value.trim().length > 0);
    }

    messageInput.addEventListener('input', () => {
      messageInput.style.height = 'auto';
      messageInput.style.height = Math.min(messageInput.scrollHeight, 120) + 'px';
      updateSendBtn();
    });

    function handleKeyDown(e) {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
      }
    }

    function sendQuick(text) {
      messageInput.value = text;
      updateSendBtn();
      sendMessage();
    }

    function toggleSidebar() {
      sidebar.classList.toggle('open');
      sidebarOverlay.classList.toggle('show');
    }

    async function sendMessage() {
      if (isProcessing) return;
      const message = messageInput.value.trim();
      if (!message) return;

      isProcessing = true;

      if (welcomePage.parentElement) {
        welcomePage.style.display = 'none';
      }

      let conv = conversations.find(c => c.id === currentConvId);
      if (!conv) { newChat(); conv = conversations[0]; }

      if (conv.messages.length === 0) {
        conv.title = message.slice(0, 20) + (message.length > 20 ? '...' : '');
        currentChatTitle.textContent = conv.title;
        renderChatList();
      }

      conv.messages.push({ role: 'user', content: message });
      addMessageElement(message, 'user', true);

      messageInput.value = '';
      messageInput.style.height = 'auto';
      updateSendBtn();

      const typingId = showTyping();

      try {
        const body = { message, mode: currentMode };
        if (settings.customPrompt) body.customPrompt = settings.customPrompt;

        const response = await fetch(API_URL, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(body),
        });

        const data = await response.json();
        removeTyping(typingId);

        if (data.error) {
          conv.messages.push({ role: 'assistant', content: '\u51fa\u9519\u4e86\uff1a' + data.error });
          addMessageElement('\u51fa\u9519\u4e86\uff1a' + data.error, 'assistant', true);
        } else {
          conv.messages.push({ role: 'assistant', content: data.reply });
          addMessageElement(data.reply, 'assistant', true);
        }
      } catch (error) {
        removeTyping(typingId);
        conv.messages.push({ role: 'assistant', content: '\u7f51\u7edc\u51fa\u95ee\u9898\u4e86\uff0c\u8bf7\u7a0d\u540e\u518d\u8bd5 \ud83d\ude22' });
        addMessageElement('\u7f51\u7edc\u51fa\u95ee\u9898\u4e86\uff0c\u8bf7\u7a0d\u540e\u518d\u8bd5 \ud83d\ude22', 'assistant', true);
      }

      saveConversations();
      isProcessing = false;
      messageInput.focus();
    }

    function addMessageElement(content, role, scroll = true) {
      const msgDiv = document.createElement('div');
      msgDiv.className = 'message ' + role;
      const time = new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' });
      const avatarUrl = getCurrentAvatar();
      const avatarHtml = avatarUrl
        ? `<img src="${avatarUrl}" alt="avatar">`
        : '\ud83e\uded8';

      msgDiv.innerHTML = `
        <div class="msg-avatar">${avatarHtml}</div>
        <div>
          <div class="msg-bubble">${escapeHtml(content)}</div>
          <div class="msg-time">${time}</div>
        </div>
      `;
      chatMessages.appendChild(msgDiv);
      if (scroll) scrollToBottom();
    }

    function showTyping() {
      const id = 'typing-' + Date.now();
      const div = document.createElement('div');
      div.className = 'message assistant';
      div.id = id;
      const avatarUrl = getCurrentAvatar();
      const avatarHtml = avatarUrl
        ? `<img src="${avatarUrl}" alt="avatar">`
        : '\ud83e\uded8';
      div.innerHTML = `
        <div class="msg-avatar">${avatarHtml}</div>
        <div class="msg-bubble">
          <div class="typing-dots"><span></span><span></span><span></span></div>
        </div>
      `;
      chatMessages.appendChild(div);
      scrollToBottom();
      return id;
    }

    function removeTyping(id) {
      const el = document.getElementById(id);
      if (el) el.remove();
    }

    function scrollToBottom() {
      chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    function escapeHtml(text) {
      const div = document.createElement('div');
      div.textContent = text;
      return div.innerHTML;
    }

    // 初始化
    loadSettings();
    loadConversations();
  </script>
'''

# 读取原始文件
with open(r'C:\Users\Administrator\aionclaw\project\chatbot-public\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 找到 <script> 标签并替换
script_start = content.index('  <script>')
html_part = content[:script_start]
new_content = html_part + new_js + '\n</body>\n</html>'

with open(r'C:\Users\Administrator\aionclaw\project\chatbot-public\index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f'Done! Total length: {len(new_content)}')
