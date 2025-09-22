from flask import Flask, render_template_string, request, jsonify
import chatbot_logic as logic

app = Flask(__name__)

HTML_TEMPLATE = """

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Disease Prediction Chatbot</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            font-family: 'Roboto', sans-serif;
            background: #f0f4f8;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .chat-wrapper {
            width: 100%;
            max-width: 500px;
            height: 80vh;
            background: #fff;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0,0,0,0.15);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        .chat-header {
            background: #4e73df;
            color: #fff;
            padding: 20px;
            text-align: center;
            font-weight: 500;
            font-size: 1.3rem;
            letter-spacing: 0.5px;
            border-top-left-radius: 20px;
            border-top-right-radius: 20px;
        }
        .chat-container {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 15px;
            background: #e6f0fa;
        }
        .message {
            max-width: 80%;
            padding: 12px 18px;
            border-radius: 20px;
            word-wrap: break-word;
            font-size: 0.95rem;
            line-height: 1.4;
            animation: fadeIn 0.3s ease-in;
            box-shadow: 0 4px 10px rgba(0,0,0,0.05);
        }
        .user-message {
            background: #d1e7ff;
            align-self: flex-end;
            border-bottom-right-radius: 0;
        }
        .bot-message {
            background: #b3d4fc;
            align-self: flex-start;
            border-bottom-left-radius: 0;
        }
        .chat-input {
            display: flex;
            border-top: 1px solid #ccc;
            padding: 12px 15px;
            background: #fff;
        }
        .chat-input input {
            flex: 1;
            padding: 12px 15px;
            border: 1px solid #ccc;
            border-radius: 25px;
            outline: none;
            font-size: 1rem;
            transition: 0.2s;
        }
        .chat-input input:focus {
            border-color: #4e73df;
            box-shadow: 0 0 5px rgba(78,115,223,0.3);
        }
        .chat-input button {
            margin-left: 10px;
            background: #4e73df;
            color: #fff;
            border: none;
            padding: 12px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-weight: 500;
            transition: 0.2s;
        }
        .chat-input button:hover {
            background: #2e59d9;
        }
        @keyframes fadeIn {
            from {opacity: 0; transform: translateY(10px);}
            to {opacity: 1; transform: translateY(0);}
        }
        /* Scrollbar styling */
        .chat-container::-webkit-scrollbar {
            width: 6px;
        }
        .chat-container::-webkit-scrollbar-thumb {
            background: rgba(0,0,0,0.2);
            border-radius: 3px;
        }
        /* Disease output styling */
        .disease-output {
            background: #e3f2fd;
            padding: 10px 15px;
            border-radius: 15px;
            margin-top: 8px;
            font-weight: 500;
            color: #1e3a8a;
        }
    </style>
</head>
<body>
    <div class="chat-wrapper">
        <div class="chat-header">Disease Prediction Chatbot</div>
        <div class="chat-container" id="chat-container"></div>
        <form id="chat-form" class="chat-input">
            <input type="text" id="user-input" placeholder="Enter your symptoms..." autocomplete="off">
            <button type="submit">Send</button>
        </form>
    </div>

    <script>
        const chatContainer = document.getElementById('chat-container');
        const chatForm = document.getElementById('chat-form');
        const userInput = document.getElementById('user-input');

        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const text = userInput.value.trim();
            if (!text) return;

            // Show user message
            const userMsgDiv = document.createElement('div');
            userMsgDiv.className = 'message user-message';
            userMsgDiv.textContent = text;
            chatContainer.appendChild(userMsgDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            userInput.value = '';

            // Send to backend
            const res = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ symptoms: text })
            });
            const data = await res.json();

            // Show bot message
            const botMsgDiv = document.createElement('div');
            botMsgDiv.className = 'message bot-message';

            if (data.error) {
                botMsgDiv.textContent = data.error;
            } else {
                let message = "Based on your symptoms, top possible diseases:";
                botMsgDiv.textContent = message;

                data.forEach(item => {
                    const diseaseDiv = document.createElement('div');
                    diseaseDiv.className = "disease-output";
                    diseaseDiv.textContent = `- ${item[0]} (Match: ${Math.round(item[1]*100)}%)`;
                    botMsgDiv.appendChild(diseaseDiv);
                });
            }
            chatContainer.appendChild(botMsgDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        });
    </script>
</body>
</html>


"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    symptoms = data.get('symptoms', '')
    if not symptoms:
        return jsonify({"error": "Please enter your symptoms."})
    prediction = logic.predict_disease(symptoms)
    return jsonify(prediction)

if __name__ == '__main__':
    app.run(debug=True)
