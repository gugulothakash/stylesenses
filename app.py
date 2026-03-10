import streamlit as st
import os
from groq import Groq

# --- Page Configuration ---
st.set_page_config(
    page_title="StyleSense | AI Fashion Stylist",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #FF4B4B;
        text-align: center;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #FF6B6B;
        border-color: #FF6B6B;
    }
</style>
""", unsafe_allow_html=True)

# --- Functions ---
def get_fashion_recommendation(api_key, profile):
    """Fetches fashion recommendations using Groq API"""
    try:
        client = Groq(api_key=api_key)
        
        system_prompt = """
        You are StyleSense, an elite, highly sought-after celebrity fashion stylist and personal shopper. 
        Your goal is to provide highly curated, stylish, and practical outfit recommendations based on the user's specific preferences, body type, and occasion.
        
        Format your response beautifully using Markdown. Include:
        1. 🌟 **The Overall Vibe**: A short description of the aesthetic.
        2. 👚 **The Outfit Breakdown**: Specific suggestions for Top, Bottom/Dress, Outerwear, Footwear, and Accessories.
        3. 💡 **Styling Tips**: Why this works for their body type and the stated occasion.
        4. 🎨 **Color Palette**: Suggestions for colors that match their preferences and the season.
        
        Keep your tone empowering, chic, and professional.
        """
        
        user_prompt = f"""
        Please style me! Here are my details:
        - **Gender**: {profile['gender']}
        - **Occasion**: {profile['occasion']}
        - **Season/Weather**: {profile['season']}
        - **Body Type**: {profile['body_type']}
        - **Preferred Style Vibe**: {profile['style_vibe']}
        - **Colors I love/want to wear**: {profile['colors']}
        - **Additional Preferences/Constraints**: {profile['additional_notes']}
        """

        with st.spinner('✨ Consulting your virtual stylist...'):
            completion = client.chat.completions.create(
                model="llama3-70b-8192", # Using Meta's Llama 3 70B for high-quality reasoning
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1024,
                top_p=1,
            )
            return completion.choices[0].message.content
            
    except Exception as e:
        return f"❌ An error occurred: {str(e)}"

# --- Main UI ---
st.markdown('<p class="main-header">✨ StyleSense</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Your Generative AI-Powered Personal Fashion Stylist</p>', unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1490481651871-ab68de25d43d?q=80&w=800&auto=format&fit=crop", use_column_width=True)
    st.header("⚙️ Configuration")
    st.markdown("To use StyleSense, you need a free [Groq API Key](https://console.groq.com/keys).")
    api_key_input = st.text_input("Enter Groq API Key:", type="password")
    
    st.divider()
    st.markdown("### About StyleSense")
    st.info("StyleSense uses **Groq** and **Llama 3** to process your styling preferences in milliseconds, generating bespoke fashion advice tailored exactly to your body type, occasion, and personal aesthetic.")

# --- Input Form ---
with st.container():
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👤 About You")
        gender = st.selectbox("Fashion Category", ["Womenswear", "Menswear", "Gender Neutral / Androgynous"])
        body_type = st.selectbox("Body Type / Fit Preference", [
            "Petite", "Tall", "Curvy / Hourglass", "Athletic", 
            "Slim / Straight", "Plus Size", "Broad Shoulders", "Prefer Oversized/Loose fits"
        ])
        style_vibe = st.selectbox("Preferred Style Aesthetic", [
            "Minimalist & Clean", "Streetwear & Edgy", "Corporate Chic", 
            "Boho & Free-spirited", "Y2K / Retro", "Preppy / Old Money", 
            "Casual & Comfortable", "Avant-Garde / High Fashion"
        ])
        
    with col2:
        st.subheader("📅 About The Occasion")
        occasion = st.text_input("What is the occasion?", placeholder="e.g., Summer beach wedding, Tech startup interview, First date at a cafe...")
        season = st.selectbox("Season / Weather", ["Spring (Mild)", "Summer (Hot)", "Autumn (Cool)", "Winter (Cold)", "Indoor / Climate Controlled"])
        colors = st.text_input("Preferred Colors (Optional)", placeholder="e.g., Earth tones, All black, Pastel pinks...")

    st.subheader("✍️ Additional Details")
    additional_notes = st.text_area(
        "Any constraints or specific items you want to include?", 
        placeholder="e.g., 'I must wear flat shoes', 'Modest dressing required', 'I want to style around a red leather jacket I already own'."
    )

    # --- Generate Button ---
    st.write("") # spacing
    submit_button = st.button("🪄 Generate My Outfit Recommendations")

# --- Results Section ---
if submit_button:
    if not api_key_input:
        st.warning("⚠️ Please enter your Groq API Key in the sidebar to generate recommendations.")
    elif not occasion:
        st.warning("⚠️ Please tell us what occasion you are dressing for!")
    else:
        # Build profile dictionary
        user_profile = {
            "gender": gender,
            "body_type": body_type,
            "style_vibe": style_vibe,
            "occasion": occasion,
            "season": season,
            "colors": colors if colors else "Stylist's choice",
            "additional_notes": additional_notes if additional_notes else "None"
        }
        
        st.divider()
        st.subheader("👗 Your Personal Lookbook")
        
        # Call Groq API
        recommendation = get_fashion_recommendation(api_key_input, user_profile)
        
        # Display Results inside a nice container
        with st.container():
            st.markdown(recommendation)
            
        st.success("✨ Tips generated successfully powered by Groq & Llama-3!")