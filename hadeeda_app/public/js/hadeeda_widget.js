/* 
  Hadeeda Chat Widget for EthioBiz 
  Glassmorphism Style | n8n Integration
*/

(function () {
    console.log("Hadeeda Chat: Initializing... Bismillah.");

    // Function to load external scripts
    function loadScript(src) {
        return new Promise((resolve, reject) => {
            const script = document.createElement('script');
            script.src = src;
            script.type = 'module';
            script.onload = resolve;
            script.onerror = reject;
            document.head.appendChild(script);
        });
    }

    // Function to load external styles
    function loadStyle(href) {
        const link = document.createElement('link');
        link.rel = 'stylesheet';
        link.href = href;
        document.head.appendChild(link);
    }

    // Main Initialization
    async function initHadeeda() {
        try {
            // 1. Fetch Settings from Backend
            const response = await fetch('/api/method/hadeeda_app.hadeeda_app.api.get_chat_settings');
            if (!response.ok) throw new Error('Failed to fetch settings');
            const data = await response.json();
            const config = data.message || {};

            if (!config.chat_widget_visibility) {
                console.log("Hadeeda Chat: Widget disabled in settings.");
                return;
            }

            // 2. Load n8n Chat Bundle
            loadStyle('https://unpkg.com/@n8n/chat/dist/style.css');
            await loadScript('https://unpkg.com/@n8n/chat/dist/chat.bundle.es.js');

            // 3. Initialize Chat
            if (window.Chat && window.Chat.createChat) {
                window.Chat.createChat({
                    webhookUrl: config.chat_webhook_url,
                    webhookConfig: {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        }
                    },
                    showWelcomeMessage: true,
                    welcomeMessage: config.chat_welcome_message || 'Bismillah! How can I assist you today?',
                    title: config.chat_title || 'Hadeeda Assistant',
                    subtitle: 'Powered by EthioBiz AI',
                    mode: 'window',
                    target: '#hadeeda-chat-root',
                    branding: {
                        logo: config.branding_theme || 'https://ethiobiz.et/assets/ethiobiz/images/logo.png',
                        name: 'EthioBiz',
                        welcomeText: 'Hadeeda AI'
                    },
                    style: {
                        primaryColor: '#2F6B4F', // Magala Earth Green
                        backgroundColor: 'transparent'
                    },
                    i18n: {
                        en: {
                            title: config.chat_title || 'Hadeeda Assistant',
                            inputPlaceholder: 'Type your message...',
                            sendButtonTooltip: 'Send Message'
                        }
                    }
                });

                // Apply Glassmorphism overrides dynamically if needed
                setTimeout(() => {
                    const chatWindow = document.querySelector('.n8n-chat-window');
                    if (chatWindow) {
                        chatWindow.classList.add('hadeeda-glass');
                    }
                }, 1000); // Slight delay to ensure render
            }

        } catch (error) {
            console.error("Hadeeda Chat Error:", error);
        }
    }

    // Create Root Element
    if (!document.getElementById('hadeeda-chat-root')) {
        const root = document.createElement('div');
        root.id = 'hadeeda-chat-root';
        document.body.appendChild(root);
    }

    // Run Init
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initHadeeda);
    } else {
        initHadeeda();
    }

})();
