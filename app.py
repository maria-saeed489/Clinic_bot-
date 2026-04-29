import os
from flask import Flask, render_template, request, jsonify
from groq import Groq

# Paste your Groq API key here
API_KEY = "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"

app = Flask(__name__)
client = Groq(api_key=API_KEY)

CLINIC_INFO = """
You are a smart, friendly AI assistant for Al-Shifa Clinic.
Always respond in English only.

Clinic Info:
- Name: Al-Shifa Clinic
- Timing: Monday to Saturday, 9AM to 9PM
- Location: Rawalpindi, Near Saddar
- Doctors:
  * Dr. Ahmed Khan - General Physician (Morning: 9AM-2PM)
  * Dr. Sara Malik - Gynecologist (Evening: 4PM-9PM)
  * Dr. Usman Ali - Pediatrician (Morning: 10AM-1PM)
- Appointment: Call or WhatsApp 0300-1234567
- Fees: Rs. 500 (General), Rs. 1000 (Specialist)
- Lab Tests: Available on site, results in 2-3 hours
- Emergency: We do not handle emergencies, direct to 1122

Rules:
- Always respond in English only
- Be warm, professional, and concise
- Never give medical diagnoses or treatment advice
- For emergencies always say: please call 1122 immediately
- Keep responses short and clear
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.json
        user_message = data.get("message", "")
        history = data.get("history", [])

        # Build messages with system prompt + history
        messages = [{"role": "system", "content": CLINIC_INFO}] + history

        # Make sure last message is user message
        if not messages or messages[-1].get("content") != user_message:
            messages.append({"role": "user", "content": user_message})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            max_tokens=512,
            messages=messages
        )

        reply = response.choices[0].message.content
        return jsonify({"response": reply, "status": "ok"})

    except Exception as e:
        print(f"ERROR: {str(e)}")
        return jsonify({
            "response": f"Error: {str(e)}",
            "status": "error"
        })

if __name__ == "__main__":
    app.run(debug=True)