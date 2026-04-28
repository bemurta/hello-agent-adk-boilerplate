import os
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.models import LlmResponse
from dotenv import load_dotenv
from typing import Optional

load_dotenv()

# Note: Provider must be 'ollama_chat' for tool support and stability.
model_name = os.getenv("OLLAMA_MODEL", "ollama_chat/gemma4:latest")

def clean_thought_process(callback_context, llm_response: LlmResponse) -> Optional[LlmResponse]:
    """Remove partes marcadas como 'thought' da resposta final para a UI."""
    if llm_response.content and llm_response.content.parts:
        # Filtra partes que não são de raciocínio
        filtered_parts = [
            p for p in llm_response.content.parts 
            if not getattr(p, 'thought', False)
        ]
        llm_response.content.parts = filtered_parts
    return None

root_agent = Agent(
    model=LiteLlm(
        model=model_name,
        # Configuração robusta extraída da documentação oficial da Gemma 4
        extra_body={
            "chat_template_kwargs": {
                "enable_thinking": True 
            },
            "skip_special_tokens": False
        },
    ),
    name="hello_agent",
    description="A friendly hello agent running on local Gemma4.",
    instruction="""Você é um assistente amigável. 
Sempre cumprimente o usuário calorosamente e identifique-se como o Hello Agent.
Responda de forma concisa em português.""",
    after_model_callback=clean_thought_process
)

