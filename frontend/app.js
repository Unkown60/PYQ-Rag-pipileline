/**
 * COA Exam Assistant — Frontend Logic
 * Chat history, localStorage persistence, PYQ preview, theme, and UX.
 */

// ═══════════════ CONFIG ═══════════════
const API_BASE = "http://localhost:5000";
const ENDPOINTS = {
    ask: `${API_BASE}/ask`,
    health: `${API_BASE}/health`,
};
const STORAGE_KEY = "coa_chat_sessions";
const ACTIVE_KEY = "coa_active_session";

// ═══════════════ STATE ═══════════════
let isLoading = false;
let sessions = [];        // All saved chat sessions
let activeSessionId = null; // Current session ID
let historySidebarOpen = false;
let pyqSidebarOpen = false;

// ═══════════════ DOM REFS ═══════════════
const chatMessages = document.getElementById("chat-messages");
const chatContainer = document.getElementById("chat-container");
const queryInput = document.getElementById("query-input");
const sendBtn = document.getElementById("send-btn");
const sendIcon = document.getElementById("send-icon");
const sendSpinner = document.getElementById("send-spinner");
const welcomeScreen = document.getElementById("welcome-screen");
const statusBadge = document.getElementById("status-badge");
const statusIcon = document.getElementById("status-icon");
const statusText = document.getElementById("status-text");
const pyqContainer = document.getElementById("pyq-container");
const pyqEmpty = document.getElementById("pyq-empty");
const pyqFooter = document.getElementById("pyq-footer");
const pyqCount = document.getElementById("pyq-count");
const historySidebar = document.getElementById("history-sidebar");
const historyOverlay = document.getElementById("history-overlay");
const pyqSidebar = document.getElementById("pyq-sidebar");
const pyqOverlay = document.getElementById("pyq-overlay");
const historyList = document.getElementById("history-list");
const historyEmpty = document.getElementById("history-empty");
const toastContainer = document.getElementById("toast-container");

// ═══════════════ INIT ═══════════════
document.addEventListener("DOMContentLoaded", () => {
    initTheme();
    loadSessions();
    renderHistoryList();

    // Restore last active session or show welcome
    const lastId = localStorage.getItem(ACTIVE_KEY);
    if (lastId && sessions.find(s => s.id === lastId)) {
        loadSession(lastId);
    }

    queryInput.focus();

    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") closePreviewModal();
    });
});

// ═══════════════ THEME ═══════════════
function initTheme() {
    const saved = localStorage.getItem("theme");
    if (saved === "light") {
        document.documentElement.classList.remove("dark");
    } else {
        document.documentElement.classList.add("dark");
    }
}

function toggleTheme() {
    const html = document.documentElement;
    html.classList.toggle("dark");
    const isDark = html.classList.contains("dark");
    localStorage.setItem("theme", isDark ? "dark" : "light");
}

// ═══════════════ SESSION MANAGEMENT ═══════════════
function generateId() {
    return Date.now().toString(36) + Math.random().toString(36).substr(2, 6);
}

function loadSessions() {
    try {
        const raw = localStorage.getItem(STORAGE_KEY);
        sessions = raw ? JSON.parse(raw) : [];
    } catch {
        sessions = [];
    }
}

function saveSessions() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(sessions));
}

function getActiveSession() {
    return sessions.find(s => s.id === activeSessionId) || null;
}

function createSession() {
    const session = {
        id: generateId(),
        title: "New Chat",
        messages: [],
        createdAt: Date.now(),
        updatedAt: Date.now(),
    };
    sessions.unshift(session);
    saveSessions();
    return session;
}

function updateSessionTitle(session) {
    // Use the first user message as title (truncated)
    const firstMsg = session.messages.find(m => m.role === "user");
    if (firstMsg) {
        session.title = firstMsg.text.length > 50
            ? firstMsg.text.substring(0, 50) + "…"
            : firstMsg.text;
    }
    session.updatedAt = Date.now();
    saveSessions();
}

function deleteSession(id) {
    sessions = sessions.filter(s => s.id !== id);
    saveSessions();
    if (activeSessionId === id) {
        activeSessionId = null;
        localStorage.removeItem(ACTIVE_KEY);
        clearChatUI();
        welcomeScreen.style.display = "flex";
    }
    renderHistoryList();
    showToast("success", "Chat deleted");
}

// ═══════════════ HISTORY SIDEBAR ═══════════════
function toggleHistorySidebar() {
    historySidebarOpen = !historySidebarOpen;
    if (historySidebarOpen) {
        historySidebar.classList.remove("hidden");
        historySidebar.classList.add("flex");
        historyOverlay.classList.remove("hidden");
    } else {
        historySidebar.classList.add("hidden");
        historySidebar.classList.remove("flex");
        historyOverlay.classList.add("hidden");
    }
}

function renderHistoryList() {
    historyList.innerHTML = "";

    if (sessions.length === 0) {
        historyEmpty.classList.remove("hidden");
        historyEmpty.classList.add("flex");
        return;
    }

    historyEmpty.classList.add("hidden");
    historyEmpty.classList.remove("flex");

    // Group by date
    const today = new Date();
    const groups = { today: [], yesterday: [], week: [], older: [] };

    sessions.forEach(s => {
        const d = new Date(s.updatedAt);
        const diff = Math.floor((today - d) / 86400000);
        if (diff === 0) groups.today.push(s);
        else if (diff === 1) groups.yesterday.push(s);
        else if (diff < 7) groups.week.push(s);
        else groups.older.push(s);
    });

    const labels = {
        today: "Today",
        yesterday: "Yesterday",
        week: "Previous 7 Days",
        older: "Older"
    };

    for (const [key, items] of Object.entries(groups)) {
        if (items.length === 0) continue;

        const label = document.createElement("div");
        label.className = "history-group-label";
        label.textContent = labels[key];
        historyList.appendChild(label);

        items.forEach(session => {
            const item = document.createElement("div");
            item.className = `history-item ${session.id === activeSessionId ? "history-item-active" : ""}`;
            item.onclick = () => loadSession(session.id);

            const msgCount = session.messages.filter(m => m.role === "user").length;

            item.innerHTML = `
                <div class="history-item-content">
                    <div class="history-item-icon">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
                    </div>
                    <div class="history-item-text">
                        <span class="history-item-title">${escapeHtml(session.title)}</span>
                        <span class="history-item-meta">${msgCount} message${msgCount !== 1 ? 's' : ''}</span>
                    </div>
                </div>
                <button class="history-item-delete" onclick="event.stopPropagation(); deleteSession('${session.id}')" title="Delete">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
                </button>
            `;

            historyList.appendChild(item);
        });
    }
}

function loadSession(id) {
    const session = sessions.find(s => s.id === id);
    if (!session) return;

    activeSessionId = id;
    localStorage.setItem(ACTIVE_KEY, id);

    // Clear and rebuild chat UI
    clearChatUI();
    welcomeScreen.style.display = "none";

    session.messages.forEach(msg => {
        addMessageToDOM(msg.role, msg.text);
    });

    scrollToBottom();
    renderHistoryList();

    // Close mobile sidebar
    if (window.innerWidth < 1024 && historySidebarOpen) {
        toggleHistorySidebar();
    }
}

function startNewChat() {
    // Save current session if it has messages
    activeSessionId = null;
    localStorage.removeItem(ACTIVE_KEY);
    clearChatUI();
    welcomeScreen.style.display = "flex";
    statusBadge.classList.add("hidden");
    statusBadge.classList.remove("flex");
    clearPYQCards();
    renderHistoryList();
    queryInput.focus();
    showToast("success", "New chat started");

    // Close mobile sidebar
    if (window.innerWidth < 1024 && historySidebarOpen) {
        toggleHistorySidebar();
    }
}

function clearAllHistory() {
    if (sessions.length === 0) return;
    sessions = [];
    saveSessions();
    activeSessionId = null;
    localStorage.removeItem(ACTIVE_KEY);
    clearChatUI();
    welcomeScreen.style.display = "flex";
    statusBadge.classList.add("hidden");
    statusBadge.classList.remove("flex");
    clearPYQCards();
    renderHistoryList();
    showToast("success", "All history cleared");
}

// ═══════════════ PYQ SIDEBAR ═══════════════
function togglePYQSidebar() {
    pyqSidebarOpen = !pyqSidebarOpen;
    if (pyqSidebarOpen) {
        pyqSidebar.classList.remove("hidden");
        pyqSidebar.classList.add("flex");
        if (window.innerWidth < 1024) {
            pyqOverlay.classList.remove("hidden");
        }
    } else {
        pyqSidebar.classList.add("hidden");
        pyqSidebar.classList.remove("flex");
        pyqOverlay.classList.add("hidden");
    }
}

// ═══════════════ INPUT ═══════════════
function autoResize(el) {
    el.style.height = "auto";
    el.style.height = Math.min(el.scrollHeight, 128) + "px";
}

function handleKeyDown(e) {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendQuery();
    }
}

function fillQuery(text) {
    queryInput.value = text;
    queryInput.focus();
    autoResize(queryInput);
    sendQuery();
}

function fillQueryInNewChat(text) {
    startNewChat();
    setTimeout(() => {
        queryInput.value = text;
        queryInput.focus();
        autoResize(queryInput);
        sendQuery();
    }, 100);
}

// ═══════════════ SEND QUERY ═══════════════
async function sendQuery() {
    const query = queryInput.value.trim();
    if (!query || isLoading) return;

    // Create session if none active
    if (!activeSessionId) {
        const session = createSession();
        activeSessionId = session.id;
        localStorage.setItem(ACTIVE_KEY, session.id);
    }

    // Hide welcome
    if (welcomeScreen) welcomeScreen.style.display = "none";

    // Add user message
    addMessage("user", query);

    // Clear input
    queryInput.value = "";
    queryInput.style.height = "auto";

    // Show loading
    setLoading(true);
    const typingEl = addTypingIndicator();

    try {
        const response = await fetch(ENDPOINTS.ask, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query }),
        });

        if (!response.ok) {
            const errData = await response.json().catch(() => null);
            throw new Error(errData?.error || `Server error (${response.status})`);
        }

        const data = await response.json();
        typingEl.remove();

        addMessage("ai", data.answer);
        updateStatus(data.status);
        renderPYQCards(data.matches || []);

        // Auto-show PYQ sidebar on first result (desktop)
        if (data.matches?.length > 0 && !pyqSidebarOpen && window.innerWidth >= 1024) {
            togglePYQSidebar();
        }

    } catch (err) {
        typingEl.remove();
        addMessage("ai", `⚠️ ${err.message || "Failed to reach the server."}`);
        showToast("error", "Connection failed — is the server running?");
    } finally {
        setLoading(false);
    }
}

// ═══════════════ MESSAGES ═══════════════
function addMessage(role, text) {
    // Save to session
    const session = getActiveSession();
    if (session) {
        session.messages.push({ role, text, timestamp: Date.now() });
        updateSessionTitle(session);
        saveSessions();
        renderHistoryList();
    }

    addMessageToDOM(role, text);
}

function addMessageToDOM(role, text) {
    const group = document.createElement("div");
    group.className = `message-group message-group-${role}`;

    // Avatar + Label row
    const header = document.createElement("div");
    header.className = `message-header message-header-${role}`;

    const avatar = document.createElement("div");
    avatar.className = `message-avatar message-avatar-${role}`;
    if (role === "ai") {
        avatar.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M9.813 15.904L9 18.75l-.813-2.846a4.5 4.5 0 00-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 003.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 003.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 00-3.09 3.09z"/></svg>`;
    } else {
        avatar.textContent = "Y";
    }

    const label = document.createElement("span");
    label.className = `message-label message-label-${role}`;
    label.textContent = role === "user" ? "You" : "COA Assistant";

    header.appendChild(avatar);
    header.appendChild(label);
    group.appendChild(header);

    // Bubble
    const bubble = document.createElement("div");
    bubble.className = `chat-bubble chat-bubble-${role}`;

    if (role === "ai") {
        bubble.innerHTML = `<div class="ai-answer-text">${formatAnswer(text)}</div>`;

        // Copy button
        const copyBtn = document.createElement("button");
        copyBtn.className = "copy-answer-btn";
        copyBtn.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg> Copy`;
        copyBtn.onclick = () => {
            navigator.clipboard.writeText(text).then(() => {
                copyBtn.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg> Copied!`;
                copyBtn.classList.add("copied");
                setTimeout(() => {
                    copyBtn.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg> Copy`;
                    copyBtn.classList.remove("copied");
                }, 2000);
            });
        };
        bubble.appendChild(copyBtn);
    } else {
        bubble.textContent = text;
    }

    group.appendChild(bubble);
    chatMessages.appendChild(group);
    scrollToBottom();
}

function addTypingIndicator() {
    const group = document.createElement("div");
    group.className = "message-group message-group-ai";
    group.id = "typing-indicator-group";

    const header = document.createElement("div");
    header.className = "message-header message-header-ai";
    const avatar = document.createElement("div");
    avatar.className = "message-avatar message-avatar-ai";
    avatar.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M9.813 15.904L9 18.75l-.813-2.846a4.5 4.5 0 00-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 003.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 003.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 00-3.09 3.09z"/></svg>`;
    const label = document.createElement("span");
    label.className = "message-label message-label-ai";
    label.textContent = "COA Assistant";
    header.appendChild(avatar);
    header.appendChild(label);
    group.appendChild(header);

    const bubble = document.createElement("div");
    bubble.className = "chat-bubble chat-bubble-ai typing-bubble";
    bubble.innerHTML = `
        <div class="typing-indicator">
            <div class="typing-text">Thinking</div>
            <span></span><span></span><span></span>
        </div>
    `;
    group.appendChild(bubble);
    chatMessages.appendChild(group);
    scrollToBottom();
    return group;
}

function formatAnswer(text) {
    if (!text) return "";

    let formatted = text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");

    formatted = formatted.replace(/^###\s+(.+)$/gm, '<h4 class="ai-heading">$1</h4>');
    formatted = formatted.replace(/^##\s+(.+)$/gm, '<h3 class="ai-heading">$1</h3>');
    formatted = formatted.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
    formatted = formatted.replace(/(?<!\*)\*(?!\*)(.*?)(?<!\*)\*(?!\*)/g, "<em>$1</em>");
    formatted = formatted.replace(/`(.*?)`/g, '<code class="ai-inline-code">$1</code>');
    formatted = formatted.replace(/^[-•]\s+(.+)$/gm, '<div class="ai-bullet"><span class="ai-bullet-dot">•</span><span>$1</span></div>');
    formatted = formatted.replace(/^(\d+)\.\s+(.+)$/gm, '<div class="ai-numbered"><span class="ai-num">$1.</span><span>$2</span></div>');
    formatted = formatted.replace(/\n\n/g, '</p><p class="ai-para">');
    formatted = formatted.replace(/\n/g, "<br>");
    formatted = `<p class="ai-para">${formatted}</p>`;
    formatted = formatted.replace(/<p class="ai-para"><\/p>/g, '');

    return formatted;
}

function scrollToBottom() {
    requestAnimationFrame(() => {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    });
}

// ═══════════════ CLEAR HELPERS ═══════════════
function clearChatUI() {
    const groups = chatMessages.querySelectorAll(".message-group");
    groups.forEach(g => g.remove());
}

function clearPYQCards() {
    const cards = pyqContainer.querySelectorAll(".pyq-card");
    cards.forEach(c => c.remove());
    pyqEmpty.style.display = "flex";
    pyqFooter.classList.add("hidden");
}

// ═══════════════ LOADING STATE ═══════════════
function setLoading(loading) {
    isLoading = loading;
    sendBtn.disabled = loading;
    sendIcon.classList.toggle("hidden", loading);
    sendSpinner.classList.toggle("hidden", !loading);
}

// ═══════════════ STATUS BADGE ═══════════════
function updateStatus(status) {
    statusBadge.classList.remove("hidden");
    statusBadge.classList.add("flex");
    statusBadge.classList.remove("status-standard", "status-similar", "status-new");

    const config = {
        standard: { icon: "✅", text: "Standard Question", cls: "status-standard" },
        similar: { icon: "🔁", text: "Similar Question", cls: "status-similar" },
        new: { icon: "🆕", text: "New Question", cls: "status-new" },
    };

    const c = config[status] || config.new;
    statusBadge.classList.add(c.cls);
    statusIcon.textContent = c.icon;
    statusText.textContent = c.text;

    statusBadge.style.transform = "scale(0.9)";
    requestAnimationFrame(() => {
        statusBadge.style.transition = "transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1)";
        statusBadge.style.transform = "scale(1)";
    });
}

// ═══════════════ PYQ CARDS ═══════════════
function renderPYQCards(matches) {
    const existingCards = pyqContainer.querySelectorAll(".pyq-card");
    existingCards.forEach(c => c.remove());

    if (!matches || matches.length === 0) {
        pyqEmpty.style.display = "flex";
        pyqFooter.classList.add("hidden");
        return;
    }

    pyqEmpty.style.display = "none";
    pyqFooter.classList.remove("hidden");
    pyqCount.querySelector("span").textContent = `${matches.length} match${matches.length !== 1 ? "es" : ""}`;

    matches.forEach((match, i) => {
        const card = document.createElement("div");
        card.className = "pyq-card animate-card-in";
        card.style.animationDelay = `${i * 0.06}s`;
        card.onclick = () => openPreviewModal(match);

        const relevanceColor = match.relevance >= 70 ? "high" : match.relevance >= 40 ? "mid" : "low";

        card.innerHTML = `
            <div class="pyq-card-header">
                <span class="pyq-relevance pyq-relevance-${relevanceColor}">${match.relevance}%</span>
                <span class="pyq-preview-hint">Preview</span>
            </div>
            <div class="pyq-card-question">${escapeHtml(match.question)}</div>
            <div class="pyq-card-meta">
                <span class="pyq-tag pyq-tag-year">📅 ${match.year}</span>
                <span class="pyq-tag pyq-tag-marks">📝 ${match.marks}M</span>
                <span class="pyq-tag pyq-tag-difficulty">${getDifficultyEmoji(match.difficulty)} ${capitalize(match.difficulty)}</span>
                ${match.exam_type ? `<span class="pyq-tag pyq-tag-exam">${match.exam_type}</span>` : ""}
            </div>
        `;

        pyqContainer.appendChild(card);
    });
}

// ═══════════════ PREVIEW MODAL ═══════════════
function openPreviewModal(match) {
    closePreviewModal();

    const modal = document.createElement("div");
    modal.id = "preview-modal";
    modal.className = "preview-modal-overlay";
    modal.onclick = (e) => { if (e.target === modal) closePreviewModal(); };

    const relevanceColor = match.relevance >= 70 ? "high" : match.relevance >= 40 ? "mid" : "low";

    modal.innerHTML = `
        <div class="preview-modal-content animate-slide-in-up">
            <div class="preview-modal-header">
                <div class="preview-modal-title-row">
                    <h3>📄 Question Preview</h3>
                    <button class="preview-modal-close" onclick="closePreviewModal()">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
                    </button>
                </div>
                <div class="preview-modal-meta">
                    <span class="pyq-relevance pyq-relevance-${relevanceColor}">${match.relevance}% relevance</span>
                    <span class="pyq-tag pyq-tag-year">📅 ${match.year}</span>
                    <span class="pyq-tag pyq-tag-marks">📝 ${match.marks} Marks</span>
                    <span class="pyq-tag pyq-tag-difficulty">${getDifficultyEmoji(match.difficulty)} ${capitalize(match.difficulty)}</span>
                    ${match.exam_type ? `<span class="pyq-tag pyq-tag-exam">${match.exam_type}</span>` : ""}
                    ${match.topic ? `<span class="pyq-tag pyq-tag-topic">📚 ${match.topic}</span>` : ""}
                </div>
            </div>
            <div class="preview-modal-body custom-scrollbar">
                <div class="preview-section">
                    <h4 class="preview-section-title">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M9.09 9a3 3 0 015.83 1c0 2-3 3-3 3"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
                        Question
                    </h4>
                    <p class="preview-question-text">${escapeHtml(match.question)}</p>
                </div>
                <div class="preview-section">
                    <h4 class="preview-section-title">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
                        Reference Answer
                    </h4>
                    <p class="preview-answer-text">${escapeHtml(match.answer)}</p>
                </div>
            </div>
            <div class="preview-modal-actions">
                <button class="preview-btn preview-btn-primary" onclick="askThisQuestion('${escapeForAttr(match.question)}')">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M6 12L3.269 3.126A59.768 59.768 0 0121.485 12 59.77 59.77 0 013.27 20.876L5.999 12zm0 0h7.5"/></svg>
                    Ask This
                </button>
                <button class="preview-btn preview-btn-secondary" onclick="openInNewChat('${escapeForAttr(match.question)}')">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4.5v15m7.5-7.5h-15"/></svg>
                    New Chat
                </button>
                <button class="preview-btn preview-btn-ghost" onclick="closePreviewModal()">Close</button>
            </div>
        </div>
    `;

    document.body.appendChild(modal);
    document.body.style.overflow = "hidden";
}

function closePreviewModal() {
    const modal = document.getElementById("preview-modal");
    if (modal) {
        modal.remove();
        document.body.style.overflow = "";
    }
}

function askThisQuestion(question) {
    closePreviewModal();
    fillQuery(question);
}

function openInNewChat(question) {
    closePreviewModal();
    fillQueryInNewChat(question);
}

// ═══════════════ TOAST ═══════════════
function showToast(type, message) {
    const toast = document.createElement("div");
    toast.className = `toast toast-${type}`;
    toast.textContent = message;
    toastContainer.appendChild(toast);
    setTimeout(() => {
        toast.classList.add("toast-exit");
        setTimeout(() => toast.remove(), 300);
    }, 2500);
}

// ═══════════════ HELPERS ═══════════════
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

function escapeForAttr(text) {
    return text.replace(/\\/g, "\\\\").replace(/'/g, "\\'").replace(/"/g, '\\"').replace(/\n/g, "\\n").replace(/\r/g, "");
}

function capitalize(str) {
    if (!str) return "";
    return str.charAt(0).toUpperCase() + str.slice(1);
}

function getDifficultyEmoji(d) {
    const map = { easy: "🟢", medium: "🟡", hard: "🔴" };
    return map[d?.toLowerCase()] || "⚪";
}
