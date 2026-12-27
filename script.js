// =========================
// CHATBOT JAVASCRIPT
// =========================

document.addEventListener("DOMContentLoaded", function () {

    const chatbotContainer =
        document.getElementById("chatbot-container");

    const chatbotIcon =
        document.getElementById("chatbot-icon");

    const closeButton =
        document.getElementById("close-btn");

    const sendBtn =
        document.getElementById("send-btn");

    const chatbotInput =
        document.getElementById("chatbot-input");

    const chatbotMessages =
        document.getElementById("chatbot-messages");


    // =========================
    // OPEN CHATBOT
    // =========================

    chatbotIcon.addEventListener("click", function () {

        chatbotContainer.classList.remove("hidden");

        chatbotIcon.style.display = "none";

        chatbotInput.focus();

    });


    // =========================
    // CLOSE CHATBOT
    // =========================

    closeButton.addEventListener("click", function () {

        chatbotContainer.classList.add("hidden");

        chatbotIcon.style.display = "flex";

    });


    // =========================
    // SEND BUTTON
    // =========================

    sendBtn.addEventListener("click", sendMessage);


    // =========================
    // ENTER KEY
    // =========================

    chatbotInput.addEventListener("keydown", function (event) {

        if (event.key === "Enter") {

            event.preventDefault();

            sendMessage();

        }

    });


    // =========================
    // SEND MESSAGE
    // =========================

    function sendMessage() {

        const userMessage =
            chatbotInput.value.trim();


        // Don't send empty message

        if (userMessage === "") {

            return;

        }


        // Show user message

        appendMessage(
            "user",
            userMessage
        );


        // Clear input

        chatbotInput.value = "";


        // Disable button

        sendBtn.disabled = true;


        // Show thinking message

        const thinkingMessage =
            appendMessage(
                "bot",
                "Thinking..."
            );


        // Get AI response

        getBotResponse(
            userMessage,
            thinkingMessage
        );

    }


    // =========================
    // DISPLAY MESSAGE
    // =========================

    function appendMessage(
        sender,
        message
    ) {

        const messageElement =
            document.createElement("div");


        messageElement.classList.add(
            "message",
            sender
        );


        messageElement.textContent =
            message;


        chatbotMessages.appendChild(
            messageElement
        );


        // Scroll down

        chatbotMessages.scrollTop =
            chatbotMessages.scrollHeight;


        return messageElement;

    }


    // =========================
    // GET AI RESPONSE
    // =========================

    async function getBotResponse(
        userMessage,
        thinkingMessage
    ) {

        try {

            const response =
                await fetch(
                    "/api/chat",
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            message:
                                userMessage
                        })
                    }
                );


            const data =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    data.error ||
                    "Server error"
                );

            }


            // Replace Thinking...

            thinkingMessage.textContent =
                data.reply;


        }

        catch (error) {

            console.error(
                "Chatbot error:",
                error
            );


            thinkingMessage.textContent =
                "Sorry, I couldn't connect to the AI. Please try again.";

        }


        // Enable button

        sendBtn.disabled = false;


        // Focus input

        chatbotInput.focus();


        // Scroll down

        chatbotMessages.scrollTop =
            chatbotMessages.scrollHeight;

    }

});