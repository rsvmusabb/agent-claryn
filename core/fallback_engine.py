import sys
import os
import json
import inspect
from dotenv import load_dotenv
from openai import OpenAI
from tools import tools_agent

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

load_dotenv(override=True)

# Konfigurasi Groq sebagai Backup
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
groq_client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)
GROQ_MODEL = "llama-3.3-70b-versatile"  # Menggunakan model Llama 3 yang stabil di Groq

import typing
from typing import Any
import logging

# Konfigurasi logger untuk engine fallback
logger = logging.getLogger("FallbackEngine")
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def _map_type_to_json_schema(py_type: Any) -> dict:
    """Memetakan tipe data Python ke JSON Schema tipe."""
    if py_type == int:
        return {"type": "integer"}
    elif py_type == float:
        return {"type": "number"}
    elif py_type == bool:
        return {"type": "boolean"}
    elif hasattr(py_type, "__origin__") and py_type.__origin__ == list:
        return {"type": "array", "items": {"type": "string"}}
    return {"type": "string"}

def generate_schema(func: typing.Callable) -> dict:
    """Membaca signature dan docstring fungsi untuk membuat JSON schema kompatibel dengan API OpenAI/Groq."""
    sig = inspect.signature(func)
    schema = {
        "type": "function",
        "function": {
            "name": func.__name__,
            "description": func.__doc__ or "Fungsi tool",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
    for name, param in sig.parameters.items():
        param_type = _map_type_to_json_schema(param.annotation)
        schema["function"]["parameters"]["properties"][name] = param_type
        if param.default == inspect.Parameter.empty:
            schema["function"]["parameters"]["required"].append(name)
    return schema
# Daftar tool yang sudah diconvert untuk Groq
groq_tools = [generate_schema(func) for func in tools_agent]
# Dictionary untuk mengeksekusi nama fungsi ke kode aslinya
tools_map = {func.__name__: func for func in tools_agent}

# Menyimpan riwayat chat khusus Groq
groq_chat_history = []

def chat_dengan_groq(system_prompt: str, user_input: str) -> str:
    global groq_chat_history
    
    if not groq_chat_history:
        groq_chat_history.append({"role": "system", "content": system_prompt})
        
    groq_chat_history.append({"role": "user", "content": user_input})
    
    try:
        # Loop maksimal 7 iterasi untuk agentic multi-tool sequence
        for step in range(7):
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=groq_chat_history,
                tools=groq_tools,
                tool_choice="auto",
                temperature=0.4
            )
            
            response_message = response.choices[0].message
            
            # Jika model meminta untuk menjalankan tool
            if response_message.tool_calls:
                groq_chat_history.append(response_message)
                
                for tool_call in response_message.tool_calls:
                    function_name = tool_call.function.name
                    function_args = json.loads(tool_call.function.arguments)
                    
                    print(f"⚙️ [GROQ FALLBACK] Mengeksekusi Tool: {function_name} -> {function_args}")
                    
                    # Eksekusi fungsi python
                    func_to_call = tools_map.get(function_name)
                    if func_to_call:
                        try:
                            function_response = str(func_to_call(**function_args))
                        except Exception as e:
                            function_response = f"Error saat eksekusi: {e}"
                    else:
                        function_response = "Fungsi tidak ditemukan."
                        
                    # Kirim hasil tool kembali ke riwayat chat
                    groq_chat_history.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": function_response,
                    })
                # Lanjut ke iterasi berikutnya untuk mengecek apakah AI butuh tool lain
                continue
            else:
                # Model selesai menjalankan tools dan memberikan teks final
                final_teks = response_message.content or "Tugas selesai dikerjakan ya Bos manis~ 🌸"
                groq_chat_history.append({"role": "assistant", "content": final_teks})
                return final_teks
                
        return "Tugas udah selesai semua Claryn proses ya Bos manis~ 🌸"
            
    except Exception as e:
        return f"Groq Fallback Error: {e}"
