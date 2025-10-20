const API_BASE = (window.API_BASE || window.location.origin).replace(/\/$/, '');

const topicEl = document.getElementById('topic');
const typeEl = document.getElementById('contentType');
const toneEl = document.getElementById('tone');
const wordCountEl = document.getElementById('wordCount');
const generateBtn = document.getElementById('generateBtn');
const resultEl = document.getElementById('result');
const downloadTxtBtn = document.getElementById('downloadTxt');
const downloadPdfBtn = document.getElementById('downloadPdf');

function setLoading(isLoading) {
  generateBtn.disabled = isLoading;
  generateBtn.textContent = isLoading ? 'Generating…' : 'Generate Content';
}

async function generateContent() {
  const topic = (topicEl.value || '').trim();
  if (!topic) {
    alert('Please enter a topic or keywords.');
    topicEl.focus();
    return;
  }

  const payload = {
    topic,
    content_type: typeEl.value,
    tone: toneEl.value,
    word_count: parseInt(wordCountEl.value, 10)
  };

  setLoading(true);
  resultEl.value = '';

  try {
    const res = await fetch(`${API_BASE}/generate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.detail || `Request failed: ${res.status}`);
    }

    const data = await res.json();
    resultEl.value = data.content || '';
  } catch (e) {
    console.error(e);
    alert(`Failed to generate content: ${e.message}`);
  } finally {
    setLoading(false);
  }
}

function downloadTxt() {
  const blob = new Blob([resultEl.value || ''], { type: 'text/plain;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'generated-content.txt';
  a.click();
  URL.revokeObjectURL(url);
}

function downloadPdf() {
  const { jsPDF } = window.jspdf;
  const doc = new jsPDF({ unit: 'pt', format: 'a4' });
  const lineHeight = 16;
  const margin = 40;
  const maxWidth = 515; // a4 width - margins
  const text = resultEl.value || '';
  const lines = doc.splitTextToSize(text, maxWidth);
  let y = margin;
  lines.forEach(line => {
    if (y > 800) {
      doc.addPage();
      y = margin;
    }
    doc.text(line, margin, y);
    y += lineHeight;
  });
  doc.save('generated-content.pdf');
}

generateBtn.addEventListener('click', generateContent);
downloadTxtBtn.addEventListener('click', downloadTxt);
downloadPdfBtn.addEventListener('click', downloadPdf);


