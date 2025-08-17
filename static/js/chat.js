
function sendMessage() {
    const input = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const message = input.value;
    if (!message) return;
    chatBox.innerHTML += `<div><b>You:</b> ${message}</div>`;
    input.value = '';
    fetch('/get_response', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message })
    })
    .then(res => res.json())
    .then(data => {
        chatBox.innerHTML += `<div><b>AI:</b> ${data.response}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight;
    });
}

// Add event listener for Enter key
document.addEventListener('DOMContentLoaded', function() {
    const input = document.getElementById('user-input');
    input.addEventListener('keydown', function(event) {
        if (event.key === 'Enter') {
            sendMessage();
        }
    });
});
