import google.generativeai as genai
import os

# It's best practice to store your API key as an environment variable
# and access it like this: genai.configure(api_key=os.environ["GEMINI_API_KEY"])
# For this example, we'll pass it directly.
genai.configure(api_key="YOUR_API_KEY")

# --- Model Configuration ---
# See https://ai.google.dev/models/gemini for model options
generation_config = {
  "temperature": 0.9,
  "top_p": 1,
  "top_k": 1,
  "max_output_tokens": 2048,
}

# --- Initialize the Model ---
model = genai.GenerativeModel(
    model_name="gemini-pro",
    generation_config=generation_config,
)

# --- Send a Prompt ---
prompt = "Write a short, fun poem about a robot who discovers coffee."
print("--- My Prompt ---")
print(f"{prompt}\n")

# --- Get the Response ---
response = model.generate_content(prompt)
print("--- Gemini's Response ---")
print(response.text)
