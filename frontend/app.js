const API_BASE = "http://127.0.0.1:8000";
let editor;
let currentFile = null;

require.config({ paths: { vs: "https://cdn.jsdelivr.net/npm/monaco-editor@0.50.0/min/vs" } });
require(["vs/editor/editor.main"], () => {
    editor = monaco.editor.create(document.getElementById("editor"), {
        value: "// Open a file from the sidebar to begin",
        language: "python",
        theme: "vs-dark",
        fontSize: 14,
        automaticLayout: true,
    });
    loadFileList();
});

async function loadFileList() {
    const res = await fetch(`${API_BASE}/api/files`);
    const data = await res.json();
    const list = document.getElementById("file-list");
    list.innerHTML = "";
    data.files.forEach((filename) => {
        const li = document.createElement("li");
        li.textContent = filename;
        li.onclick = () => openFile(filename, li);
        list.appendChild(li);
    });
}

async function openFile(filename, listItem) {
    const res = await fetch(`${API_BASE}/api/files/${filename}`);
    const data = await res.json();
    editor.setValue(data.content);
    currentFile = filename;
    document.getElementById("current-file").textContent = filename;

    // highlight the active file in the sidebar
    document.querySelectorAll("#file-list li").forEach((li) => li.classList.remove("active"));
    if (listItem) listItem.classList.add("active");

    const ext = filename.split(".").pop();
    const langMap = { py: "python", js: "javascript", java: "java", cpp: "cpp", c: "c" };
    monaco.editor.setModelLanguage(editor.getModel(), langMap[ext] || "plaintext");
}

// --- Loading state helper ---
// Disables the button and swaps its label while an async action runs,
// then always restores it afterward (even if the request fails).
async function withLoading(button, loadingLabel, fn) {
    const originalText = button.textContent;
    button.disabled = true;
    button.textContent = loadingLabel;
    try {
        await fn();
    } catch (err) {
        setOutput(`Error: ${err.message}`);
    } finally {
        button.disabled = false;
        button.textContent = originalText;
    }
}

document.getElementById("save-btn").onclick = () => {
    const btn = document.getElementById("save-btn");
    withLoading(btn, "Saving...", async () => {
        if (!currentFile) return alert("No file open");
        await fetch(`${API_BASE}/api/files/save`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ filename: currentFile, content: editor.getValue() }),
        });
        setOutput("Saved.");
    });
};

document.getElementById("explain-btn").onclick = () => {
    const btn = document.getElementById("explain-btn");
    withLoading(btn, "Explaining...", async () => {
        const selection = editor.getModel().getValueInRange(editor.getSelection());
        const code = selection || editor.getValue();
        if (!code.trim()) return setOutput("Select some code first.");

        setOutput("Thinking...");
        const res = await fetch(`${API_BASE}/api/explain`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ code, language: currentLanguage() }),
        });
        const data = await res.json();
        setOutput(data.explanation);
    });
};

document.getElementById("fix-btn").onclick = () => {
    const btn = document.getElementById("fix-btn");
    withLoading(btn, "Fixing...", async () => {
        const code = editor.getValue();
        setOutput("Analyzing for bugs...");
        const res = await fetch(`${API_BASE}/api/fix`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ code, language: currentLanguage() }),
        });
        const data = await res.json();

        if (data.was_changed) {
            editor.setValue(data.fixed_code);
            setOutput(`Fixed:\n${data.issues_found}`);
        } else {
            setOutput(`No issues found:\n${data.issues_found}`);
        }
    });
};

document.getElementById("chat-btn").onclick = () => {
    const btn = document.getElementById("chat-btn");
    withLoading(btn, "...", async () => {
        const question = document.getElementById("chat-question").value;
        if (!question.trim()) return;
        setOutput("Thinking...");
        const res = await fetch(`${API_BASE}/api/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question, file_content: editor.getValue() }),
        });
        const data = await res.json();
        setOutput(data.answer);
        document.getElementById("chat-question").value = "";
    });
};

function currentLanguage() {
    return editor.getModel().getLanguageId();
}
function setOutput(text) {
    document.getElementById("ai-output").textContent = text;
}