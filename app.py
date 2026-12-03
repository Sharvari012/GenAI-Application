import streamlit as st
from google import genai

print("Streamlit version:", st.__version__)
print("Google GenAI imported successfully!")


# PAGE CONFIGURATION

st.set_page_config(
    page_title="AI Greeting Card Assistant",
    page_icon="💌",
    layout="centered"
)

# APPLICATION TITLE

st.title("💌 QuickGreetings AI")

st.write(
    "Create personalized greeting messages "
    "for your loved ones using AI."
)


# GEMINI API CONFIGURATION

try:
    api_key = st.secrets["GEMINI_API_KEY"]

    if not api_key:
        st.error("Gemini API key is missing. Please add it to secrets.toml.")
        st.stop()

    client = genai.Client(api_key=api_key)

    MODEL_NAME = "gemini-3.5-flash-lite"

except KeyError:
    st.error(
        "Gemini API key not found! "
        "Please configure GEMINI_API_KEY in .streamlit/secrets.toml."
    )
    st.stop()
    

# USER INPUT SECTION

st.subheader("🎨 Create Your Greeting Card")

occasion = st.text_input(
    "Enter the occasion",
    placeholder="Example: Birthday, Anniversary, Wedding"
)

recipient = st.text_input(
    "Who is this greeting for?",
    placeholder="Example: My best friend, Mother, Brother"
)

tone = st.selectbox(
    "Choose your preferred tone",
    options=[
        "Funny",
        "Formal",
        "Heartfelt",
        "Emotional",
        "Romantic",
        "Inspirational"
    ]
)



# GENERATE GREETING MESSAGE

if st.button("✨ Generate Message", use_container_width=True):

    # Validate user inputs
    if not occasion.strip() or not recipient.strip():
        st.warning("Please fill in both the occasion and recipient fields.")

    else:

        # STEP 6: PROMPT ENGINEERING

        prompt = f"""
        You are a professional greeting card writer
        working for a company called QuickGreetings AI.

        Your task is to create a personalized greeting card message.

        User Details:
        - Occasion: {occasion}
        - Recipient: {recipient}
        - Desired Tone: {tone}

        Instructions:
        1. Write a creative and personalized greeting message.
        2. Match the requested tone.
        3. Make the message warm, natural, and meaningful.
        4. Avoid generic and repetitive sentences.
        5. Include suitable emojis where appropriate.
        6. Keep the message between 50 and 100 words.
        7. Do not include explanations about how you generated it.
        8. Return only the greeting card message.

        Generate the greeting message now.
        """

# STEP 7: CALL GEMINI API

        try:
            with st.spinner("Generating your greeting message..."):

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt
                )

                if response.text:
                    st.success("Greeting generated successfully!")

                    st.subheader("Your Greeting Card Message 💌")
                    st.write(response.text)

                else:
                    st.warning("No message was generated.")

        except Exception as e:
            st.error(f"Unable to generate the greeting message: {e}")
    

# FOOTER

st.divider()

st.caption(
    "💖 Powered by QuickGreetings AI | "
    "Built using Python, Streamlit and Google Gemini"
)