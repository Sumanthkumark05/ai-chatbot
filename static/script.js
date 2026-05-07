async function sendMessage() {

    const messageInput = document.getElementById('message');

    const message = messageInput.value;

    const response = await fetch('/chat', {

        method: 'POST',

        headers: {
            'Content-Type': 'application/json'
        },

        body: JSON.stringify({
            message
        })
    });

    const data = await response.json();

    const chatBox = document.getElementById('chat-box');

    chatBox.innerHTML += `
        <p><b>You:</b> ${message}</p>
        <p><b>Bot:</b> ${data.reply}</p>
    `;

    messageInput.value = '';
}