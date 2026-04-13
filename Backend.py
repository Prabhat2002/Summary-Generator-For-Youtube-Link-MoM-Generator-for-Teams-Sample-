import os
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

# Load env
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize LLM
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    temperature=0.3,
    model="llama-3.3-70b-versatile"
)

#Extract Video ID
def extract_video_id(link):
    if "youtu.be" in link:
        return link.split("/")[-1].split("?")[0]
    elif "youtube.com" in link:
        return link.split("v=")[-1].split("&")[0]
    else:
        return None

#Transcript Fetching
def get_transcript(link):
    video_id = extract_video_id(link)
    if not video_id:
        return None, "Invalid YouTube link."
    try:
        #YoutubeTranscriptApi does not support all videos, 
        #especially if they are long or have auto-generated captions disabled. 
        #Handle exceptions gracefully.
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)
                # Step 2: Try preferred languages
        #try:
        #    transcript = transcript_list.find_transcript(['en', 'hi'])
        #except:
        #   # Step 3: fallback → first available
        #    transcript = list(transcript_list)[0]
        # Step 4: Fetch transcript
        #data = transcript.fetch()
        
        text = " ".join([item.text for item in transcript])
        return text, None

    except Exception as e:
        return None, f"Error fetching transcript: {str(e)}"

#MoM Generation Logic
def generate_mom(link):
    transcript, error = get_transcript(link)
    if error:
        return error
    prompt = PromptTemplate(
        input_variables=["text"],
        template="""
You are a professional meeting assistant.
Convert the below transcript into:
1. 📌 Summary  
2. 🧠 Key Discussion Points  
3. ✅ Action Items (with owner if possible)
Keep it clear and structured.
Transcript:
{text}
"""
    )

    chain = prompt | llm | StrOutputParser()

    response = chain.invoke({"text": transcript})
    return response
