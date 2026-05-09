document.addEventListener('DOMContentLoaded', () => {
    const notesInput = document.getElementById('notesInput');
    const generateBtn = document.getElementById('generateBtn');
    const prdResult = document.getElementById('prdResult');
    const emptyState = document.getElementById('emptyState');
    const loader = document.getElementById('loader');
    const outputActions = document.getElementById('outputActions');
    const copyBtn = document.getElementById('copyBtn');
    const exportBtn = document.getElementById('exportBtn');
    const toast = document.getElementById('toast');

    let currentPrdRaw = '';

    const showToast = (message, color = '#10b981') => {
        toast.textContent = message;
        toast.style.backgroundColor = color;
        toast.style.display = 'block';
        setTimeout(() => {
            toast.style.display = 'none';
        }, 3000);
    };

    generateBtn.addEventListener('click', async () => {
        const notes = notesInput.value.trim();
        if (!notes) {
            showToast('Please enter some notes first!', '#ef4444');
            return;
        }

        // UI State: Loading
        generateBtn.disabled = true;
        emptyState.style.display = 'none';
        prdResult.style.display = 'none';
        outputActions.style.display = 'none';
        loader.style.display = 'flex';

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ notes })
            });

            const data = await response.json();

            if (data.error) {
                throw new Error(data.error);
            }

            currentPrdRaw = data.prd;
            prdResult.innerHTML = marked.parse(data.prd);
            
            // UI State: Success
            loader.style.display = 'none';
            prdResult.style.display = 'block';
            prdResult.classList.add('fade-in');
            outputActions.style.display = 'flex';
            
        } catch (error) {
            console.error(error);
            showToast('Error: ' + error.message, '#ef4444');
            loader.style.display = 'none';
            emptyState.style.display = 'flex';
        } finally {
            generateBtn.disabled = false;
        }
    });

    copyBtn.addEventListener('click', () => {
        navigator.clipboard.writeText(currentPrdRaw).then(() => {
            showToast('Copied to clipboard!');
        });
    });

    exportBtn.addEventListener('click', async () => {
        if (!currentPrdRaw) return;

        exportBtn.disabled = true;
        const originalText = exportBtn.innerHTML;
        exportBtn.innerHTML = 'Exporting...';

        try {
            const response = await fetch('/export', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prd: currentPrdRaw })
            });

            if (response.ok) {
                const blob = await response.blob();
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `PRD_${new Date().getTime()}.pdf`;
                document.body.appendChild(a);
                a.click();
                a.remove();
                showToast('PDF Exported Successfully!');
            } else {
                showToast('Export failed', '#ef4444');
            }
        } catch (error) {
            showToast('Export error', '#ef4444');
        } finally {
            exportBtn.disabled = false;
            exportBtn.innerHTML = originalText;
        }
    });
});
