// Inside sendMessage function...

// 1. Add User Message
addMessage(text, 'user-msg');

// 2. Send to your Backend API
fetch('YOUR_API_ENDPOINT_HERE', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: text })
})
.then(response => response.json())
.then(data => {
    // 3. Display Bot Response
    addMessage(data.reply, 'bot-msg'); 
})
.catch(error => {
    console.error('Error:', error);
});