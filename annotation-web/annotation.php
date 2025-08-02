<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Annotation For Multimodal Emotion Recognition</title>
    <style>
        body {
            color: skyblue;
            background-image: url("polygon-scatter-haikei.png");
            font-family: Arial, sans-serif;
        }
        .content-wrapper {
            background-color: rgba(0, 0, 0, 0.6);
            padding: 20px;
            border-radius: 15px;
            width: 80%;
            margin: auto;
            margin-top: 30px;
            color: white;
        }
        .media-container {
            text-align: center;
        }
        .video-player, .audio-player {
            display: block;
            margin: 20px auto;
            border-radius: 20px;
            background-color: #000;
            position: relative;
            overflow: hidden;
        }
        .video-player {
            width: 500px;
            height: 350px;
        }
        .audio-player {
            width: 400px;
            height: 50px;
        }
        .play-button, .pause-button {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            cursor: pointer;
            color: white;
            font-size: 20px;
        }
        .play-button {
            display: block;
        }
        .pause-button {
            display: none;
        }
        .status {
            text-align: center;
            margin-top: 20px;
        }
        .tick {
            font-size: 20px;
            margin-right: 10px;
        }
        .tick.completed::after {
            content: "✔";
            color: #39ff14; /* Fluorescent green */
        }
        .tick.pending::after {
            content: "○";
            color: #ffc107; /* Yellow */
        }
        .tick.failed::after {
            content: "✖";
            color: #dc3545; /* Red */
        }
        .manual-tick-button {
            display: block;
            width: 120px;
            margin: 20px auto;
            text-align: center;
            color: midnightblue;
            padding: 10px;
            background-color: cornflowerblue;
            border-radius: 5px;
            text-decoration: none;
            cursor: pointer;
        }
        .manual-tick-button:hover {
            background-color: skyblue;
        }
        a {
            display: block;
            width: 60px;
            margin: 20px auto;
            text-align: center;
            color: midnightblue;
            padding: 10px;
            border: 20px;
            background-color: cornflowerblue;
            border-radius: 5px;
            text-decoration: none;
        }
        a:hover {
            background-color: skyblue;
        }
        @media only screen and (max-width: 786px) {
            .content-wrapper {
                width: 90%;
                padding: 15px;
            }
            .box {
                width: 100%;
                padding: 10px;
            }
            .video-player {
                width: 100%;
                height: auto;
            }
            .audio-player {
                width: 100%;
                height: 50px;
            }
            .status {
                font-size: 14px;
            }
            .play-button, .pause-button {
                font-size: 16px; /* Adjust font size for smaller screens */
            }
        }
    </style>
</head>
<body>
    <div class="content-wrapper">
        <h1>Annotation For Multimodal Emotion Recognition</h1>

        <!-- Video Player Section -->
        <h2>Video</h2>
        <div class="media-container">
            <div class="video-player" id="videoPlayer">
                <video width="640" height="360" id="videoElement">
                    <source src="<?php echo 's' . $_GET['button'] . '.mp4'; ?>" type="video/mp4">
                    Your browser does not support the video tag.
                </video>
                <div class="play-button" id="videoPlayButton">Play</div>
                <div class="pause-button" id="videoPauseButton">Pause</div>
            </div>
        </div>

        <!-- Audio Player Section -->
        <h2>Audio</h2>
        <div class="media-container">
            <div class="audio-player" id="audioPlayer">
                <audio id="audioElement">
                    <source src="<?php echo 's' . $_GET['button'] . '.wav'; ?>" type="audio/wav">
                    Your browser does not support the audio tag.
                </audio>
                <div class="play-button" id="audioPlayButton">Play</div>
                <div class="pause-button" id="audioPauseButton">Pause</div>
            </div>
        </div>

        <!-- Transcribed Text Section -->
        <h2>Transcribed text</h2>
        <div class="media-container">
            <p id="transcribedText"><?php include 'fetch_transcript.php'; ?></p>
        </div>

        <!-- Status Section -->
        <div class="status">
            <div><span class="tick pending" id="videoStatus"></span> Video</div>
            <div><span class="tick pending" id="audioStatus"></span> Audio</div>
            <div><span class="tick pending" id="textStatus"></span> Text</div>
        </div>

        <!-- Next Link Section -->
        <a id="nextLink" href="#">Next</a>

        <div id="nextPageLink" style="display:none;">
            <a href="next.html?button=<?php echo $_GET['button']; ?>">Next</a>
        </div>
    </div>

    <script>
        // JavaScript code here
        const videoElement = document.getElementById('videoElement');
        const videoPlayButton = document.getElementById('videoPlayButton');
        const videoPauseButton = document.getElementById('videoPauseButton');
        const audioElement = document.getElementById('audioElement');
        const audioPlayButton = document.getElementById('audioPlayButton');
        const audioPauseButton = document.getElementById('audioPauseButton');
        const transcribedText = document.getElementById('transcribedText');
        const videoStatus = document.getElementById('videoStatus');
        const audioStatus = document.getElementById('audioStatus');
        const textStatus = document.getElementById('textStatus');
        const nextLink = document.getElementById('nextLink');

        // Function to fetch content based on URL parameter
        function fetchContent() {
            const transcriptUrl = "example.txt";

            fetch(transcriptUrl)
                .then(response => {
                    if (!response.ok) {
                        throw new Error('Network response was not ok');
                    }
                    return response.text();
                })
                .then(data => {
                    transcribedText.textContent = data;
                    textStatus.classList.remove('pending');
                    textStatus.classList.add('completed');
                })
                .catch(error => {
                    transcribedText.textContent = 'Failed to load transcribed text.';
                    textStatus.classList.remove('pending');
                    textStatus.classList.add('failed');
                    console.error('Error fetching transcribed text:', error);
                });

        }

        // Event listeners for video and audio controls
        videoPlayButton.addEventListener('click', function() {
            videoElement.play();
            videoPlayButton.style.display = 'none';
            videoPauseButton.style.display = 'block';
        });

        videoPauseButton.addEventListener('click', function() {
            videoElement.pause();
            videoPlayButton.style.display = 'block';
            videoPauseButton.style.display = 'none';
        });

        audioPlayButton.addEventListener('click', function() {
            audioElement.play();
            audioPlayButton.style.display = 'none';
            audioPauseButton.style.display = 'block';
        });

        audioPauseButton.addEventListener('click', function() {
            audioElement.pause();
            audioPlayButton.style.display = 'block';
            audioPauseButton.style.display = 'none';
        });

        // Listen for video end event to update status
        videoElement.addEventListener('ended', function() {
            videoPlayButton.style.display = 'block';
            videoPauseButton.style.display = 'none';
            videoStatus.classList.remove('pending');
            videoStatus.classList.add('completed');
            checkCompletion();
        });

        // Listen for audio end event to update status
        audioElement.addEventListener('ended', function() {
            audioPlayButton.style.display = 'block';
            audioPauseButton.style.display = 'none';
            audioStatus.classList.remove('pending');
            audioStatus.classList.add('completed');
            checkCompletion();
        });

        // Function to check if all tasks are completed
        function checkCompletion() {
            if (videoStatus.classList.contains('completed') &&
                audioStatus.classList.contains('completed') &&
                textStatus.classList.contains('completed')) {
                // All tasks completed, update the Next link
                nextLink.href = 'next.html'; // Set the href attribute to 'next.html'
                nextLink.textContent = 'Next'; // Optionally update the text content
            }
        }

        // Fetch content on page load
        fetchContent();

        // Redirect to login if buttonNumber is not set
        const buttonNumber = <?php echo $_GET['button']; ?>;
        if (!buttonNumber) {
            window.location.href = 'login.html';
        }

        // Session storage for progress tracking
        const progress = JSON.parse(localStorage.getItem('progress')) || {};
        const user = sessionStorage.getItem('name');

        function markAsComplete() {
            const user = sessionStorage.getItem('name');
            const buttonNumber = new URLSearchParams(window.location.search).get('button');

            // Update progress
            progress[user] = progress[user] || {};
            progress[user][buttonNumber] = true;
            localStorage.setItem('progress', JSON.stringify(progress));

            document.getElementById('status').textContent = '✔';
            document.getElementById('nextPageLink').style.display = 'block';
        }

        document.addEventListener('DOMContentLoaded', () => {
            const userProgress = progress[user] || {};
            const status = userProgress[buttonNumber] ? '✔' : '●';
            document.getElementById('status').textContent = status;

            if (userProgress[buttonNumber]) {
                document.getElementById('nextPageLink').style.display = 'block';
            }
        });
    </script>
</body>
</html>
