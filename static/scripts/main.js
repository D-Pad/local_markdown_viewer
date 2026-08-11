const contentWrap = document.getElementById('content-wrap');
const content = document.getElementById('content');
const fileTitle = document.getElementById('fileTitle');

marked.setOptions({
  gfm: true,
  breaks: false
});

const renderMarkdown = (text, name) => {
  
  content.innerHTML = marked.parse(text);

  // Highlight code blocks
  content.querySelectorAll('pre code').forEach((block) => {
    hljs.highlightElement(block);
  });

  fileTitle.textContent = name || '';

  contentWrap.style.display = 'flex';

  window.scrollTo(0, 0);
}

const getNewMarkdownFile = async (filePath) => {
  
  try {
     
    const resp = await fetch(`/markdown?file=${filePath}`)
    if (!resp.ok) {
      throw new Error(`HTTP Error: Status: ${resp.status}`);
    }
   
    const data = await resp.json();
    if (data.text && data.filePath) {
      renderMarkdown(data.text, data.filePath);  
    }
    else {
      throw new Error("Server Error: File does not exist");
    }
  }
  
  catch (error) {
    console.error("Fetch failed:", error);
  }

}

/*
// Drag and drop support, anywhere on the page
['dragenter', 'dragover'].forEach(evt => {
  document.addEventListener(evt, (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.add('dragover');
  });
});

['dragleave', 'drop'].forEach(evt => {
  document.addEventListener(evt, (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.remove('dragover');
  });
});

document.addEventListener('drop', async (e) => {
  const file = e.dataTransfer.files[0];
  await loadFile(file);
});
*/

