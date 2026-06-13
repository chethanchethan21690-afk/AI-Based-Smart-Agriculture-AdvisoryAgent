# from openai import OpenAI

# Replace with your OpenAI API Key
client = OpenAI(api_key="YOUR_API_KEY")

print("====== AI Smart Agriculture Advisory Agent ======")

crop = input("Enter Crop Name: ")
soil = input("Enter Soil Type: ")
weather = input("Enter Current Weather: ")
problem = input("Enter Crop Problem (if any): ")

prompt = f"""
You are an expert agriculture advisor.

Provide advice for:
- Crop: {crop}
- Soil Type: {soil}
- Weather: {weather}
- Problem: {problem}

Include:
1. Fertilizer recommendation
2. Irrigation advice
3. Pest or disease control
4. Best farming practices
5. Harvest tips
"""

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "system", "content": "You are a professional agriculture expert."},
        {"role": "user", "content": prompt}
    ]
)

print("\n------ AI Advisory ------\n")
print(response.choices[0].message.content)
