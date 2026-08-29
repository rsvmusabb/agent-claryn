const clarynCard = document.querySelector('.claryn-card');
const bgVideo = document.getElementById('bg-video');
const typingText = document.getElementById('typing-text');
const chatInput = document.getElementById('chat-input');
const chatForm = document.getElementById('chat-form');
const chatContent = document.getElementById('chat-content');
const bubbleContainer = document.getElementById('bubble-container');
const closeBtn = document.getElementById('close-bubble');
const speakingBadge = document.getElementById('speaking-badge');

const btnMinimize = document.getElementById('btn-minimize');
const btnClose = document.getElementById('btn-close');
const welcomeAudio = document.getElementById('welcome-audio');

let typingTimeout;
let autoHideTimeout;
let typingActive = false;

// 1. Kontrol Tampil/Sembunyi Balon Chat
function showBubble() {
    clearTimeout(autoHideTimeout);
    bubbleContainer.classList.remove("hidden");
}

function hideBubble() {
    clearTimeout(autoHideTimeout);
    bubbleContainer.classList.add("hidden");
}

function scheduleAutoHide(delayMs = 8000) {
    clearTimeout(autoHideTimeout);
    autoHideTimeout = setTimeout(() => {
        hideBubble();
    }, delayMs);
}

// 2. Interaktivitas Hover & Tombol
bubbleContainer.addEventListener('mouseenter', () => {
    clearTimeout(autoHideTimeout);
});

bubbleContainer.addEventListener('mouseleave', () => {
    if (!typingActive) {
        scheduleAutoHide(4000);
    }
});

if (closeBtn) {
    closeBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        hideBubble();
    });
}

chatInput.addEventListener('focus', () => {
    showBubble();
});

// Window Controls (Minimize & Close)
if (btnMinimize) {
    btnMinimize.addEventListener('click', () => {
        if (window.pywebview && window.pywebview.api) {
            window.pywebview.api.minimize_window();
        }
    });
}

if (btnClose) {
    btnClose.addEventListener('click', () => {
        if (window.pywebview && window.pywebview.api) {
            window.pywebview.api.close_window();
        }
    });
}

// 3. Quick Chips Shortcut
function quickAsk(text) {
    chatInput.value = text;
    chatForm.dispatchEvent(new Event('submit'));
}

// 4. Markdown Formatter
function formatMarkdown(rawText) {
    let html = rawText;
    // Format `code`
    html = html.replace(/`([^`]+)`/g, '<span class="code-pill">$1</span>');
    // Format **bold**
    html = html.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    // Format *italic*
    html = html.replace(/\*([^*]+)\*/g, '<em>$1</em>');
    return html;
}

// 5. Animasi Mengetik (Fallback) & Streaming Handlers
function animateTyping(text, speed = 18) {
    clearTimeout(typingTimeout);
    showBubble();
    typingActive = true;
    typingText.innerText = "";
    let i = 0;
    
    function typeChar() {
        if (i < text.length) {
            typingText.innerText += text.charAt(i);
            i++;
            chatContent.scrollTop = chatContent.scrollHeight;
            typingTimeout = setTimeout(typeChar, speed);
        } else {
            typingActive = false;
            typingText.innerHTML = formatMarkdown(text);
            const readDuration = Math.max(8000, Math.min(text.length * 55, 18000));
            scheduleAutoHide(readDuration);
        }
    }
    typeChar();
}

window.streamBuffer = "";

window.startStream = function() {
    clearTimeout(typingTimeout);
    showBubble();
    typingActive = true;
    window.streamBuffer = "";
    typingText.innerHTML = "*(Lagi mikir bentar ya Bos manis...)*";
    setSpeakingState(true);
};

window.appendToken = function(token) {
    if (window.streamBuffer === "") {
        typingText.innerHTML = ""; // clear loading text
    }
    window.streamBuffer += token;
    typingText.innerText = window.streamBuffer;
    chatContent.scrollTop = chatContent.scrollHeight;
};

window.finalizeStream = function(duration_ms) {
    typingActive = false;
    typingText.innerHTML = formatMarkdown(window.streamBuffer);
    chatContent.scrollTop = chatContent.scrollHeight;
    
    const readDuration = duration_ms || Math.max(8000, Math.min(window.streamBuffer.length * 55, 18000));
    scheduleAutoHide(readDuration);
    
    setTimeout(() => {
        setSpeakingState(false);
    }, 2000);
};

// 6. Kontrol Status Bicara
function setSpeakingState(isSpeaking) {
    if (isSpeaking) {
        bgVideo.classList.remove("video-dim");
        bgVideo.classList.add("video-bright");
        clarynCard.classList.add("speaking");
        if (speakingBadge) speakingBadge.classList.remove("hidden");
    } else {
        bgVideo.classList.remove("video-bright");
        bgVideo.classList.add("video-dim");
        clarynCard.classList.remove("speaking");
        if (speakingBadge) speakingBadge.classList.add("hidden");
    }
}

// 7. Terima Input dari User & Panggil Python API
chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const message = chatInput.value.trim();
    if (!message) return;

    chatInput.value = '';
    
    window.startStream();

    if (window.pywebview && window.pywebview.api) {
        try {
            const response = await window.pywebview.api.send_message(message);
            window.finalizeStream(response.duration_ms);
        } catch (error) {
            typingText.innerHTML = "❌ Maaf Bos, sistem Claryn lagi error nih...";
            setSpeakingState(false);
        }
    } else {
        animateTyping("⚠️ API Python belum terhubung!");
        setSpeakingState(false);
    }
});

// 8. Inisialisasi Standalone (Zero-Lock / Ultra Cepat)
document.addEventListener('DOMContentLoaded', () => {
    const defaultWelcome = "Halo Bos manis, Claryn disini, siap ngebantu apapun yang lo mau~ ✨";
    animateTyping(defaultWelcome, 20);
    setSpeakingState(true);
    setTimeout(() => {
        setSpeakingState(false);
    }, 7600);

    if (welcomeAudio) {
        welcomeAudio.play().catch(() => {});
    }
});
