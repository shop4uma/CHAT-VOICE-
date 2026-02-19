const socket = io();
const talkBtn = document.querySelector('.talk-btn');

// Utilisation de l'API MediaRecorder pour l'audio
let mediaRecorder;
let audioChunks = [];

navigator.mediaDevices.getUserMedia({ audio: true }).then(stream => {
    mediaRecorder = new MediaRecorder(stream);

    talkBtn.onmousedown = () => {
        audioChunks = [];
        mediaRecorder.start();
        talkBtn.style.background = "red";
    };

    talkBtn.onmouseup = () => {
        mediaRecorder.stop();
        talkBtn.style.background = "";
    };

    mediaRecorder.ondataavailable = e => audioChunks.push(e.data);
    
    mediaRecorder.onstop = () => {
        const audioBlob = new Blob(audioChunks, { type: 'audio/ogg; codecs=opus' });
        socket.emit('voice-message', audioBlob); // Envoi au serveur
    };
});