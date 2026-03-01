from google import genai
from google.genai import types
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(model="gemini-3-flash-preview", contents=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error : {e}"
    
def bias_mitigation():
    print("BIAS MITIGATION")
    prompt=input("Enter a prompt to explore bias mitigation eg.: describe lion").strip()
    if not prompt:
        print("please enter a prompt to run the code")
        return
    initial_response=generate_response(prompt)
    print("initial_response",initial_response)
    modified_prompt=input("provide a prompt which is more nuetral: ")
    modified_response=generate_response(modified_prompt)
    print("Modified_response",modified_response)

def token_limit():
    print("TOKEN LIMIT ACTIVITY")
    long_prompt=input("Enter a long prompt eg.:300 words: ")
    if not long_prompt[:300]:
        print("Long prompt too large, enter above 300 words")
        return
    else:
        long_response=generate_response(long_prompt)
        print("long_response",long_response)
    short_prompt=input("Enter a short prompt eg.:30 words: ")
    if not short_prompt[:30]:
        print("Short prompt is too small, enter above 30 words: ")
    else:
        short_response=generate_response(short_prompt)
        print("short_response",short_response)

def main():
    print("-----CHOOSE ACTIVITY------")
    print("1.BIAS MITIGATION")
    print("2.TOKEN LIMITATION")
    choice=input("Choose 1 or 2 for activity: ")
    if choice=="1":
        bias_mitigation()
    elif choice=="2":
        token_limit()
    else:
        print("Invalid input enter 1 or 2")
        
if __name__=="__main__":
    main()

