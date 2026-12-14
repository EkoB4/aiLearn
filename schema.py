from pydantic import BaseModel, Field

#bana verecegin cevabi bu 4 tema uzerinde degerlerndir 
class studyGuide(BaseModel):
    topic_summary : str = Field(description="Konunun Kisa Ozeti")
    core_concepts : list[str] = Field(description="Konunun temel kavramlari veya maddeleri")
    practice_tasks : str = Field(description="ogrenileni pekistirecek kucuk tekrar")
    next_step : str = Field(
        default="konuyu pekistirdikten sonra mini bir  kac soru ",
        description="Bir sonraki calisma onerisi"
        )