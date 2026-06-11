// WanderSquad — main.js

// Auto-dismiss flash messages after 4s
document.addEventListener('DOMContentLoaded', () => {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach(f => {
    setTimeout(() => {
      f.style.transition = 'opacity 0.4s, transform 0.4s';
      f.style.opacity = '0';
      f.style.transform = 'translateX(20px)';
      setTimeout(() => f.remove(), 400);
    }, 4000);
  });

  // Scroll chat to bottom
  const chatBox = document.getElementById('chatBox');
  if (chatBox) chatBox.scrollTop = chatBox.scrollHeight;

  // Chat input: send on Enter
  const chatInput = document.querySelector('.chat-input');
  if (chatInput) {
    chatInput.addEventListener('keydown', e => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatInput.closest('form').submit();
      }
    });
  }

  // Confirm delete / block actions
  document.querySelectorAll('.btn-block').forEach(btn => {
    btn.addEventListener('click', e => {
      if (!confirm('Block this member? They will no longer have access to the group chat.')) {
        e.preventDefault();
      }
    });
  });

  // Image preview for file inputs
  document.querySelectorAll('input[type="file"]').forEach(input => {
    input.addEventListener('change', () => {
      const file = input.files[0];
      if (!file || !file.type.startsWith('image/')) return;
      const reader = new FileReader();
      reader.onload = e => {
        let preview = input.previousElementSibling;
        if (!preview || !preview.classList.contains('file-preview')) {
          preview = document.createElement('img');
          preview.classList.add('file-preview');
          preview.style.cssText = 'width:60px;height:60px;border-radius:8px;object-fit:cover;margin-bottom:6px;';
          input.parentNode.insertBefore(preview, input);
        }
        preview.src = e.target.result;
      };
      reader.readAsDataURL(file);
    });
  });
});
