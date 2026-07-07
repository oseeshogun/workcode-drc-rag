 Verification

 1. pip install -r requirements.txt in the venv — resolver must accept new pins with langchain-core==1.2.2.
 2. Model smoke test: python -c "from agent.model import model; print(model.invoke('Bonjour').content)".
 3. Reindex: run uvicorn app.main:app, POST /indexing with the INDEXING_PWD — verify Atlas collection holds ~335 docs, no duplicates.
 4. E2E streaming: curl -N -X POST http://127.0.0.1:8000/agent/chat/stream ... with "Quelles sont les règles sur les congés payés ?" — SSE token events, model_name = deepseek-chat, answer cites article numbers.
 5. Tool regression: "Que dit l'article 6 ?" (get_article_by_number) and "structure du code" (get_work_code_structure) to confirm DeepSeek tool calling across all 3 tools.
