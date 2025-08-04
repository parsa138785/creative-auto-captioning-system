import os

# Metis AI API settings
METIS_API_KEY = os.getenv("METIS_API_KEY", "tpsg-Yty12WatXFXVFEyaA5Ti1lh8KfVkP3H")
METIS_BASE_URL = os.getenv("METIS_BASE_URL", "https://api.metisai.ir/openai/v1/audio/transcriptions")

# Local LLM settings (Llama)
# Assuming Llama is accessible via a local API endpoint (e.g., Ollama, llama.cpp server)
# If running Ollama, default is http://localhost:11434
LLAMA_API_BASE = os.getenv("LLAMA_API_BASE", "http://localhost:11434")
LLAMA_MODEL_NAME = os.getenv("LLAMA_MODEL_NAME", "llama3") # User mentioned Llama, assuming llama3

# Other settings
WHISPER_MODEL_SIZE = os.getenv("WHISPER_MODEL_SIZE", "base")
YOLO_MODEL_SIZE = os.getenv("YOLO_MODEL_SIZE", "yolov8n.pt")
TEMP_DIR = os.getenv("TEMP_DIR", "/tmp/autocaption")
MAX_VIDEO_DURATION = int(os.getenv("MAX_VIDEO_DURATION", "300"))
DEFAULT_FONT_FA = os.getenv("DEFAULT_FONT_FA", "Vazirmatn") # Persian font
DEFAULT_FONT_EN = os.getenv("DEFAULT_FONT_EN", "Arial") # English font


