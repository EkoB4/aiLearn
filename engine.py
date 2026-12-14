import os 
from dotenv import load_dotenv
from openai import OpenAI
from schema import studyGuide

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OMNIROUTE_BASE_URL","http://localhost:20128/v1"),
    api_key=os.getenv("OMNIROUTE_API_KEY")
)

MODEL_NAME = os.getenv("OMNIROUTE_MODEL","or/openrouter/nvidia/nemotron-3.5-super-vl:free")

def generate_study_guide(topic: str) -> studyGuide :
    print("Istek Gonderiliyor....", flush=True)
    systemPromt = (
        "sen teknik detayli konulari, herkesin anlayabilecegi sekilde basitlestirebilen bir calisma kocusun"
        "JSON içinde başka anahtar ekleme veya hiçbir anahtarı eksik bırakma."
        "yanitini sadece gecerli json nesnesi olarak dondur"
        "json su 4 alana sahip olmali"
        "topic_summary (str) , core_concepts (str[]) , practice_tasks (str) ,  next_step (str) "
    )
    response = client.chat.completions.create(
        model = MODEL_NAME,
        messages = [{"role": "system" , "content" : systemPromt},
                    {"role" : "user", "content": f" su konu uzerine calisma rehberi hazirla{topic}"},
                    ],
                    response_format={"type" : "json_object"},
    )
    print("Cevap Olusturuluyor", flush= True)
    raw_content = response.choices[0].message.content #jsonu alip
    print("CIKTI : ",raw_content,flush=True)
    return studyGuide.model_validate_json(raw_content) #studyGuide semasina donusturur
if __name__ == "__main__" : 
    result = generate_study_guide("Turkiyenin Illeri")
    print(result.model_dump_json(indent=2))
