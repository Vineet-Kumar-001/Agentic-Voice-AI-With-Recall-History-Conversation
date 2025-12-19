const recordBtn = document.getElementById('recordBtn');
const statusDiv = document.getElementById('status');
const chatContainer = document.getElementById('chatContainer');
const audioPlayer = document.getElementById('audioPlayer');

let isRecording = false;

recordBtn.addEventListener('mousedown', async () => {
    isRecording = true;
    statusDiv.textContent = "Listening...";
    recordBtn.classList.add('pulse', 'bg-red-600');
    recordBtn.classList.remove('bg-blue-600');
    
    await startRecording();
});

recordBtn.addEventListener('mouseup', async () => {
    if (!isRecording) return;
    isRecording = false;
    
    statusDiv.textContent = "Processing...";
    recordBtn.classList.remove('pulse', 'bg-red-600');
    recordBtn.classList.add('bg-blue-600');

    const audioBlob = await stopRecording();
    sendAudioToBackend(audioBlob);
});

async function sendAudioToBackend(blob) {
    const formData = new FormData();
    formData.append('audio_data', blob, 'recording.wav');

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.error) {
            statusDiv.textContent = "Error: " + data.error;
        } else {
            statusDiv.textContent = "Reply received";
            addMessageToChat('You', data.user_text);
            addMessageToChat('AI', data.ai_text);
            
            // Play Audio
            audioPlayer.src = data.audio_url;
            audioPlayer.play();
        }
    } catch (error) {
        console.error(error);
        statusDiv.textContent = "System Error";
    }
}

function addMessageToChat(sender, text) {
    chatContainer.classList.remove('hidden');
    const msgDiv = document.createElement('div');
    msgDiv.className = "mb-2 text-sm";
    msgDiv.innerHTML = `<span class="font-bold text-${sender === 'AI' ? 'blue' : 'green'}-400">${sender}:</span> ${text}`;
    chatContainer.appendChild(msgDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;
}