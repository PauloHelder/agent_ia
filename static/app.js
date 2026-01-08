document.addEventListener('DOMContentLoaded', () => {
    const fileListError = document.getElementById('file-list');
    const rebuildBtn = document.getElementById('btn-rebuild');
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const messagesContainer = document.getElementById('messages-container');
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');

    // --- File Management ---

    async function loadFiles() {
        try {
            const res = await fetch('/files');
            const data = await res.json();
            const fileList = document.getElementById('file-list'); // Re-select correctly inside or globally, but ensure variable match
            if (fileList) {
                fileList.innerHTML = '';
                data.files.forEach(file => {
                    const div = document.createElement('div');
                    div.className = 'file-item';

                    const fileName = document.createElement('span');
                    fileName.textContent = file;
                    fileName.style.flex = '1';

                    const deleteBtn = document.createElement('button');
                    deleteBtn.textContent = '🗑️';
                    deleteBtn.className = 'delete-btn';
                    deleteBtn.onclick = () => deleteFile(file);

                    div.appendChild(fileName);
                    div.appendChild(deleteBtn);
                    fileList.appendChild(div);
                });
            }
        } catch (err) {
            console.error('Error loading files:', err);
        }
    }

    async function deleteFile(filename) {
        if (!confirm(`Tem certeza que deseja deletar "${filename}"?`)) return;

        try {
            const res = await fetch(`/files/${encodeURIComponent(filename)}`, {
                method: 'DELETE'
            });

            if (res.ok) {
                loadFiles();
            } else {
                alert('Erro ao deletar arquivo');
            }
        } catch (err) {
            console.error(err);
            alert('Erro ao deletar arquivo');
        }
    }

    async function uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);

        try {
            dropZone.textContent = 'Enviando...';
            const res = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            if (res.ok) {
                loadFiles();
            } else {
                alert('Erro ao enviar arquivo');
            }
        } catch (err) {
            console.error(err);
        } finally {
            dropZone.innerHTML = '<p>Clique ou arraste arquivos PDF aqui</p>';
        }
    }

    // Drag and Drop
    dropZone.addEventListener('click', () => fileInput.click());

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) uploadFile(e.target.files[0]);
    });

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = '#3b82f6';
    });

    dropZone.addEventListener('dragleave', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = '#475569';
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = '#475569';
        if (e.dataTransfer.files.length > 0) uploadFile(e.dataTransfer.files[0]);
    });

    // --- Database Rebuild ---

    rebuildBtn.addEventListener('click', async () => {
        const originalText = rebuildBtn.innerText;
        rebuildBtn.disabled = true;
        rebuildBtn.innerHTML = 'Recriando... <span class="loading-spinner"></span>';

        try {
            const res = await fetch('/rebuild', { method: 'POST' });
            const data = await res.json();
            if (!res.ok) throw new Error(data.detail || 'Erro ao recriar');
            alert(data.message);
        } catch (err) {
            alert('Erro: ' + err.message);
        } finally {
            rebuildBtn.innerText = originalText;
            rebuildBtn.disabled = false;
        }
    });

    // --- Chat Logic ---

    function addMessage(text, sender) {
        const div = document.createElement('div');
        div.className = `message ${sender}`;
        // Basic Markdown-like parsing for bold text could go here, but keeping it simple for now
        div.innerHTML = text.replace(/\n/g, '<br>');
        messagesContainer.appendChild(div);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = userInput.value.trim();
        if (!text) return;

        addMessage(text, 'user');
        userInput.value = '';
        userInput.disabled = true;

        try {
            const res = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ texto: text })
            });

            const data = await res.json();
            addMessage(data.resposta, 'bot');
        } catch (err) {
            addMessage('Erro ao obter resposta. Verifique o servidor.', 'bot');
            console.error(err);
        } finally {
            userInput.disabled = false;
            userInput.focus();
        }
    });

    // Initial Load
    loadFiles();
});
