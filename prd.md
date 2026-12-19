StudyBuddy AI: Product Requirements Document (v1 / MVP)

1. Overview
StudyBuddy AI is a RAG-based study assistant. A student uploads their own study material (syllabus, previous year question papers (PYQs), notes, PDFs) and then chats with it to get answers to doubts, summaries, simple explanations, a study plan and a list of important questions. All answers are grounded in the uploaded material and show the source (file and page).
2. Problem Statement
Students have scattered material: a syllabus PDF, years of PYQs, class notes and textbooks. Before exams they struggle to:
• Find what to study first and what is actually important.
• Understand a topic quickly from their own notes.
• Plan the remaining days before the exam.
• Revise using a short summary instead of rereading everything.
Generic chatbots do not know the student’s syllabus or notes, and they can make up answers. StudyBuddy answers from the student’s own files.
3. Goals and Non-Goals for v1
Goals
1.  A student can upload PDFs and tag each as syllabus, notes or PYQ.
2.  A student can ask a doubt and get a correct answer with citations.
3.  A student can get a summary of a topic or chapter.
4.  A student can get a simple explanation of a concept.
5.  A student can get a list of important questions based on PYQs and syllabus.
6.  A student can get a day-wise study plan.
7.  The app runs end to end locally, then deploys with a public demo link.
Non-Goals (postponed to later versions)
• User login and accounts, payments, mobile app.
• Scanned or handwritten notes (OCR), images, diagrams and formula rendering.
• Voice input, flashcards, quizzes, progress tracking.
• Multi-LLM fallback, advanced reranking, hybrid search.
• Multi-language support.
4. Target Users
• Primary: engineering and college students preparing for semester exams.
• Secondary: recruiters and reviewers who test the project as a demo. The app must be easy to try without setup.
User stories
• As a student, I upload my syllabus and notes so the assistant knows my subject.
• As a student, I ask a doubt and get an answer from my notes, with the page number.
• As a student, I ask for a short summary of a unit before an exam.
• As a student, I ask for a topic to be explained in simple words.
• As a student, I ask for the important questions of a subject based on past papers.
• As a student, I tell the app my exam date and hours per day and get a study plan.
• As a recruiter, I open a demo subject that is already loaded and try the features in one minute.
5. Scope of v1: Features and Requirements
F1. Document upload and tagging
• Upload one or more PDF files (limit: 20 MB per file, 10 files per subject).
• Student selects a subject name and tags each file as Syllabus, Notes or PYQ.
• Show upload status: uploading, processing, ready, failed.
• Only text-based PDFs are supported. If no text can be extracted, show a clear message.
• Acceptance: after upload, the file appears in the subject’s document list with its tag and page count.
F2. Document processing (ingestion pipeline)
• Extract text page by page (PyMuPDF), keeping the page number.
• Clean text: remove repeated headers and footers, extra whitespace.
• Split into chunks of about 500 to 800 tokens with 10 to 15 percent overlap.
• Store metadata for every chunk: subject, file name, document type, page number.
• Create embeddings (local sentence-transformers model) and store them in the vector database.
• Acceptance: a 50-page PDF is processed in under 2 minutes on a normal laptop.
F3. Ask a doubt (Q&A with citations)
• Chat box scoped to the selected subject.
• Retrieve the top 5 to 6 relevant chunks (prefer Notes and Syllabus, not PYQs, for factual answers).
• Generate the answer with the LLM using only the retrieved context.
• Show citations as file name and page number under every answer.
• If the answer is not in the material, reply: “I could not find this in your uploaded material” instead of guessing.
• Acceptance: for 8 out of 10 test questions, the answer is correct and the cited page contains the answer.
F4. Summarise
• Student chooses a topic, unit or chapter (typed or picked from the syllabus).
• Retrieve the relevant chunks (more than for Q&A, for example 10 to 15) and produce a summary.
• Output formats: short summary (5 bullets) or detailed revision notes.
• Acceptance: summary contains the main points of the topic and cites its sources.
F5. Explain a concept
• Student types a concept. App returns a simple explanation based on the notes: definition, intuition, small example, and key points to remember for the exam.
• Option to choose the level: Simple (beginner) or Exam-ready (detailed).
• Acceptance: explanation is consistent with the uploaded notes and cites them.
F6. Important questions
• Input: subject (needs at least one PYQ file; a syllabus is recommended).
• Step 1: extract individual questions from PYQ files using the LLM (structured JSON: question text, year, marks if present).
• Step 2: map each question to a syllabus unit or topic.
• Step 3: count how often each topic appears across years and rank topics by frequency.
• Step 4: show a ranked list: topic, number of times asked, example questions, and years.
• Optional: generate a few new likely questions for the top topics, labelled as AI-generated.
• Acceptance: the output lists repeated questions and topics correctly for a sample set of 3 PYQ papers.
F7. Study plan generator
• Inputs: exam date, hours available per day, optional weak topics.
• Source of topics: syllabus units (extracted from the syllabus file).
• Output: day-wise table (date, topics, hours, activity such as learn, revise or practise PYQs), with the last days reserved for revision and PYQ practice.
• Output is structured JSON validated with Pydantic and shown as a table.
• Acceptance: all syllabus units are covered before the exam date and the daily hours are not exceeded.
F8. Demo mode
• A pre-loaded sample subject (for example Mixed Signal Design or Machine Learning) with a syllabus, notes and PYQs, so a recruiter can try every feature without uploading anything.
• A short “how to try” panel with 5 sample questions.
6. User Flow
1.  Open app, then choose a demo subject or create a new subject.
2.  Upload files and tag them (Syllabus, Notes, PYQ).
3.  Wait for processing to finish (status: Ready).
4.  Pick a mode: Ask a doubt, Summarise, Explain, Important questions, Study plan.
5.  Get the result with sources and optionally copy or download it as text.
7. Functional Architecture
Streamlit UI  <->  FastAPI backend  <->  LLM (Gemini API)
                      |
        +-------------+--------------+
        |                            |
  Vector DB (ChromaDB)       SQLite / PostgreSQL
  chunks + embeddings        subjects, documents, chat history
Components
• Frontend: Streamlit (sidebar for subject and files, main area for chat and tools).
• Backend: FastAPI with Pydantic models.
• Parsing: PyMuPDF.
• Embeddings: sentence-transformers (bge-small or MiniLM), runs locally.
• Vector store: ChromaDB, one collection per subject.
• LLM: Gemini Flash (free tier) for all generation tasks.
• Database: SQLite for v1 (switch to PostgreSQL later through SQLAlchemy).
• Orchestration: plain Python or LangChain; keep prompts in separate files.
8. API Endpoints (draft)
Method	Endpoint	Purpose
POST	/subjects	Create a subject
GET	/subjects	List subjects
POST	/subjects/{id}/documents	Upload and process a PDF with its tag
GET	/subjects/{id}/documents	List documents and status
POST	/subjects/{id}/ask	Ask a doubt (returns answer and citations)
POST	/subjects/{id}/summarise	Summarise a topic
POST	/subjects/{id}/explain	Explain a concept
POST	/subjects/{id}/important-questions	Ranked important questions
POST	/subjects/{id}/study-plan	Generate a study plan
GET	/health	Health check
9. Data Model (draft)
• Subject: id, name, created_at.
• Document: id, subject_id, file_name, doc_type (syllabus, notes, pyq), pages, status, created_at.
• Chunk metadata (in vector DB): subject_id, document_id, file_name, doc_type, page, text.
• ChatMessage: id, subject_id, role, content, sources, created_at.
• PYQQuestion: id, subject_id, document_id, question_text, year, marks, topic.
10. Prompting Rules
• Answer only from the provided context. If the context is not enough, say so.
• Always return source references (file and page).
• Keep the tone simple and student friendly; use short paragraphs and bullet points.
• For structured outputs (questions, study plan), return JSON that follows a fixed schema and validate it; retry once if invalid.
11. Non-Functional Requirements
• Performance: Q&A response within 10 seconds on average.
• Reliability: friendly error messages for LLM failures and rate limits; retry with a short delay.
• Security: API keys only in environment variables; never committed to Git; validate file type and size on upload.
• Privacy: uploaded files are used only for the student’s subject; no sharing between subjects.
• Cost: everything runs on free tiers and free open-source tools.
• Code quality: modular folders, type hints, a README with setup steps.
12. Success Metrics for v1
Metric	Target
Retrieval hit rate on 30 to 50 test questions (right page in top 5 chunks)	80 percent or more
Answers judged correct and faithful to the notes (manual check)	80 percent or more
Hallucination on out-of-scope questions (should say not found)	Under 10 percent
PDF processing time for 50 pages	Under 2 minutes
Average answer latency	Under 10 seconds
All 5 features working in the demo subject	Yes
13. Evaluation Plan
• Build a test set of 30 to 50 questions with their expected source pages from one demo subject.
• Measure retrieval hit rate and answer correctness manually, and optionally with RAGAS.
• Record the numbers in the README (this is valuable for recruiters).
14. Suggested Folder Structure
studybuddy/
  backend/
    app/
      main.py
      api/            (routes)
      services/       (ingestion, retrieval, llm, planner)
      models/         (pydantic and sqlalchemy)
      prompts/        (prompt templates)
    tests/
  frontend/
    app.py            (Streamlit)
  data/               (demo PDFs)
  eval/               (test questions, results)
  .env.example
  requirements.txt
  README.md
15. Milestones (4 weeks)
Week	Deliverable
1	PDF upload, parsing, chunking, embeddings, Chroma; basic Q&A with citations working in a notebook or Streamlit
2	FastAPI backend, SQLite models, subjects and documents, summarise and explain
3	Syllabus parsing, PYQ extraction and ranking, study plan generator
4	Demo subject, evaluation numbers, error handling, deployment, README, demo video
16. Risks and Mitigations
Risk	Mitigation
Gemini free-tier rate limits	Cache answers, add delay and retry, add a backup provider later
Poor PDF text extraction (tables, formulas, multi-column)	Test with real notes early; show a warning; plan OCR for v2
Hallucinated answers	Strict context-only prompt, citations, not-found fallback
PYQ question extraction is noisy	Use structured JSON output, review samples manually, allow retry
Scope creep	Follow this PRD; put new ideas in the v2 list
17. Future Scope (v2 and later)
• User login and saved history.
• OCR for scanned and handwritten notes, formula and image support.
• Hybrid search (BM25 plus vectors) and reranking.
• LLM fallback chain (Gemini, then Groq) and answer caching.
• Flashcards, quizzes and progress tracking.
• Study plan that adapts to quiz performance.
• Telugu and Hindi support.
• Mobile-friendly React frontend.
18. Definition of Done for v1
• A student can upload a syllabus, notes and PYQs for one subject and use all five features.
• Every answer shows citations, and out-of-scope questions get a not-found reply.
• The evaluation results are recorded.
• The app is deployed with a demo subject, and the README explains setup and architecture.
