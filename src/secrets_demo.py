import os
from dotenv import load_dotenv

load_dotenv()
cle = os.getenv("API_KEY")
print("Cle chargee :", cle[:6] + "..." if cle else "introuvable")