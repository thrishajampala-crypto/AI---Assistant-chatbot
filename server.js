const express = require("express");

const app = express();

const port = 3000;


// Allow JSON requests

app.use(express.json());


// Serve HTML, CSS and JavaScript

app.use(express.static(__dirname));


// =========================
// CHAT API
// =========================

app.post("/api/chat", async (req, res) => {

    try {

        const userMessage =
            req.body.message;


        if (!userMessage) {

            return res.status(400).json({
                error: "Message is required."
            });

        }


        // Send message to Ollama

        const response =
            await fetch(
                "http://localhost:11434/api/generate",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        model: "llama3.2",

                        prompt: userMessage,

                        stream: false

                    })
                }
            );


        if (!response.ok) {

            throw new Error(
                `Ollama returned ${response.status}`
            );

        }


        const data =
            await response.json();


        // Send AI response to browser

        res.json({

            reply: data.response

        });

    }


    catch (error) {

        console.error(
            "Ollama error:",
            error
        );


        res.status(500).json({

            error:
                "Could not connect to Ollama."

        });

    }

});


// =========================
// START SERVER
// =========================

app.listen(
    port,
    () => {

        console.log(
            `Chatbot server running at http://localhost:${port}`
        );

    }
);