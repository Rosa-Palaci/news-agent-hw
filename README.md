# News Workflow Agent — A2A Automated Multi-Source News Workflow

📌 **Descripción general**

Este repositorio implementa un workflow agent que cumple con la actividad solicitada. El flujo recibe cualquier pregunta sobre noticias recientes, utiliza dos fuentes de información (Tavily Web Search + NewsAPI), procesa y consolida la información, envía el resultado por correo electrónico y expone todo el flujo mediante un endpoint A2A construido con FastAPI. El objetivo es responder con precisión y trazabilidad ante eventos actuales.

🧠 **Arquitectura del workflow**

1. **Receive User Query** – El usuario envía su pregunta y el correo destino.
2. **Validate Input** – Se validan campos, formato de email y longitud de la consulta.
3. **Tavily Web Search** – Se consultan resultados web para contexto reciente.
4. **NewsAPI Fetching** – Se obtienen titulares y resúmenes de medios confiables.
5. **Grounding & Consolidation** – Se cruzan fuentes, se eliminan duplicados y se redacta el informe final.
6. **Email Delivery** – Se envía el reporte consolidado al correo proporcionado.
7. **Return JSON Response** – El endpoint A2A devuelve el estado, mensaje y resumen.


🗂️ **Estructura del proyecto**

```
news-agent/
│── agents/
│   └── news_agent.py
│── utils/
│   ├── email_sender.py
│   ├── tavily_client.py
│   └── newsapi_client.py
│── workflow/
│   ├── coordinator.py
│   └── steps/
│       ├── input_step.py
│       ├── websearch_step.py
│       ├── grounding_step.py
│       ├── email_step.py
│       └── output_step.py
│── main.py
│── requirements.txt
│── test_request.py
│── .env.example
│── README.md
```

⚙️ **Guía de instalación (Mac, Windows y Linux)**

1️⃣ **Clonar el repositorio**
```bash
git clone https://github.com/USERNAME/REPO_NAME.git
cd REPO_NAME
```

2️⃣ **Crear entorno virtual (venv)**
```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

3️⃣ **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4️⃣ **Configurar variables de entorno**

Crea un archivo `.env` basado en `.env.example` con las siguientes llaves:
```
TAVILY_API_KEY=your_key
NEWS_API_KEY=your_key
EMAIL_SENDER=your_email
EMAIL_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

🚀 **Ejecutar el servidor**
```bash
uvicorn main:app --reload
```

**Endpoint A2A expuesto:**
```
POST http://127.0.0.1:8000/workflow
```

🧪 **Probar la API**

- **Con script:**
```bash
python test_request.py
```

- **Con curl:**
```bash
curl -X POST http://127.0.0.1:8000/workflow \
-H "Content-Type: application/json" \
-d '{"question":"What happened with Google today?","email":"your_email"}'
```

✉️ **Email automático**

El workflow consolida las noticias y automáticamente envía la respuesta al correo electrónico indicado, asegurando que el usuario reciba el resumen verificado directamente en su bandeja de entrada.

🔐 **Notas de seguridad**

- Nunca subas tu `.env` real al repositorio; utiliza la plantilla `.env.example`.
- Emplea contraseñas de aplicación (App Password) para Gmail u otros proveedores SMTP.
- Regenera las llaves API periódicamente y utiliza un gestor de secretos seguro.


🙌 **Créditos**

Tecnológico de Monterrey · Equipo de trabajo · Actividad de Workflow Agent

Equipo 3:
- Rosa Vanessa Palacios Beltrán | A01652612
- Irving Yael López Solis | A01664809
- Diego Aguilar Torres | A01657884
- Santiago Calderón Ortega | A01663888
- Cynthia Amador Santiago | A01737854
- David Alberto Padrón Sánchez | A01663806
- Katia Geraldine Vidals Estrever | A01657587
