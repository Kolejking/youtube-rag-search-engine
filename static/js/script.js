const indexButton = document.getElementById("indexButton");
const askButton = document.getElementById("askButton");

const status = document.getElementById("status");
const videoUrls = document.getElementById("videoUrls");

const questionInput = document.getElementById("questionInput");
const chatBox = document.getElementById("chatBox");


// ----------------------
// Index Videos
// ----------------------

indexButton.addEventListener("click", async () => {

    const urls = videoUrls.value.trim();

    if (!urls) {

        status.textContent = "Please enter at least one YouTube URL.";

        return;
    }

    status.textContent = "Indexing videos...";

    try {

        const response = await fetch("/index", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                video_urls: urls

            })

        });

        const result = await response.json();

        status.textContent = result.message;

    }

    catch (error) {

        console.error(error);

        status.textContent = "Something went wrong.";

    }

});


// ----------------------
// Ask Question
// ----------------------

askButton.addEventListener("click", async () => {

    const question = questionInput.value.trim();

    if (!question) {

        return;

    }

    // Show user message
    chatBox.innerHTML += `

        <div class="user-message">

            <strong>You:</strong><br>

            ${question}

        </div>

    `;

    questionInput.value = "";

    try {

        const response = await fetch("/ask", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                question: question

            })

        });

        const result = await response.json();

        if (result.success) {

            chatBox.innerHTML += `

                <div class="bot-message">

                    <strong>AI:</strong><br>

                    ${result.answer}

                </div>

            `;

        }

        else {

            chatBox.innerHTML += `

                <div class="bot-message">

                    ${result.message}

                </div>

            `;

        }

        // Scroll to latest message
        chatBox.scrollTop = chatBox.scrollHeight;

    }

    catch (error) {

        console.error(error);

        chatBox.innerHTML += `

            <div class="bot-message">

                Something went wrong.

            </div>

        `;

    }

});