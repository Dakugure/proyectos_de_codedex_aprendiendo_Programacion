import google.generativeai as genai
from dotenv import dotenv_values

config = dotenv_values("key.env")
genai.configure(api_key=config['GEMINI_API_KEY'])

def generate_blog(paragraph_topic):
    model = genai.GenerativeModel("gemini-3.5-flash")
    prompt = "White a paragraph about the following topic: " + paragraph_topic

    response = model.generate_content(
        prompt,
        generation_config=genai.types.GenerationConfig(
            max_output_tokens=1000,
            temperature=0.3
        )
    )

    return response.text

keep_writing = True

while keep_writing:
    answer = input("White a Paragraph? Y for yes, anything else for no. ")

    if answer.upper() == "Y" or answer == "y":
        paragraph_topic = input("what should this paragraph talk about? ")
        print("\n" + generate_blog(paragraph_topic) + "\n" )
    else:
        keep_writing = False

