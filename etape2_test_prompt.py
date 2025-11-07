from etape2_text_to_prompt import create_prompt

text = input("👉 Phrase transcrite : ")
print("\n✅ Prompt généré :\n")
print(create_prompt(text))