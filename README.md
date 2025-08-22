# Core stack

- Python 3.10+
- LangChain/LangGraph o LlamaIndex (para orquestación de agentes)
- **ChromaDB** o Pinecone (vector database)
- OpenAI API (GPT-4 + embeddings)
- **Whisper** (transcripción)
- **FastAPI** (para exponer APIs entre agentes)

# Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

# Known errors

Si se presenta un error de certificado SSL como el siguiente:

```
Processing audio_0001.mp3 (id=0001) ...
  -> failed: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain (_ssl.c:1006)>
```

Puedes solucionarlo ejecutando el siguiente comando (macOS):

```bash
/Applications/Python\ 3.11/Install\ Certificates.command
```

# Arquitectura de carpetas

```bash
financial_ai/
│── .venv/                  # entorno virtual (puede llamarse financial_ai/)
│── data/                   # audios, transcripciones, noticias en bruto
│   ├── audios/
│   ├── transcripts/
│   └── processed.json      # registro de archivos procesados
│── src/                    # código fuente
│   ├── chunking.py         # funciones para dividir audios en segmentos
│   ├── constants.py        # constantes del proyecto
│   ├── ingestion.py        # funciones para la ingesta de datos
│   ├── main.py             # punto de entrada del programa
│   ├── registry.py         # registro de archivos procesados
│   ├── text_processing.py  # funciones para limpiar y procesar texto
│   └── transcription.py    # funciones para transcribir audios
│── README.md               # documentación inicial
└── requirements.txt        # dependencias del proyecto

```
