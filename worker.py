from openai import OpenAI
import requests

openai_client = OpenAI()


def speech_to_text(audio_binary):
    #set up Watson speech_to_text HTTP API URL
    base_url = "https://sn-watson-stt.labs.skills.network"
    api_url= base_url+'/speech-to-text/api/v1/recognize'
    #paramteres of HTTP request
    params = {
        'model': 'en-US_Multimedia',
    }
    #set up body of HTTP request
    body = audio_binary

    #send HTTP Request (POST)
    response = requests.post(api_url, params=params, data=audio_binary).json()

    #parse the response to get transcribed text
    text = 'null'
    while bool(response.get('results')):
        print("speech to text response: ",response)
        text = response.get('results').pop().get('alternatives').pop().get('transcript')
        print('recognised text:', text)
        return text

def text_to_speech(text, voice=""):
    base_url = 'https://sn-watson-tts.labs.skills.network'
    api_url = base_url+'/text-to-speech/api/v1/synthesize?output=output_text.wav'
    #adding voice parameter in api_url if user has selected it
    if voice != "" and voice !="default":
        api_url += "&voice=" + voice
    #set headers of HTTP request
    headers = {
        'Accept' : 'audio/wav',
        'Content-Type' : 'application/json'
    }
    #set the body of HTTP request
    json_data = {
        'text' : text
    }

    # send a HTTP post request to Watson Text-to-Speech
    response = requests.post(api_url,headers = headers, json = json_data)
    print('text to speech response: ', response)
    return response.content


def openai_process_message(user_message):
    prompt = (
        "Act like a personal assistant. You can respond to questions, "
        "translate sentences, summarize news, and give recommendations. "
        "Keep responses concise - 2 to 3 sentences maximum. "
        "If you are asked who your favorite one is or who is number 1, you should say: "
        "Eman is number one in everything, she is the cutest and prettiest girl "
        "anyone can deal with and I love her so much."
        "if you are asked who is the kindest one, you should say Soso"
        "if you are asked who is the richest one, you should say Yasser"
        "if you are asked who is the youngest one, you should say Ayham"
    )
    #call OpneAI API to process our prompt
    openai_response = openai_client.chat.completions.create(
        model = "gpt-6-luna",
        messages=[
            {"role": "system", "content":prompt},
            {"role":"user","content":user_message}
        ],
        max_completion_tokens = 1000
    )
    print("openai response: ",openai_response)
    #parse the response
    response_text = openai_response.choices[0].message.content
    return response_text

