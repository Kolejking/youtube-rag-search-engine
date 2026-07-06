from flask import Blueprint, jsonify, render_template, request

from services.pipeline_service import PipelineService
from services.question_service import QuestionService

rag_bp = Blueprint("rag", __name__)


@rag_bp.route("/")
def home():
    """
    Render the home page.
    """
    return render_template("index.html")


@rag_bp.route("/health")
def health():
    """
    Health check endpoint.
    """
    return jsonify(
        {
            "status": "healthy",
            "message": "YouTube RAG backend is running."
        }
    )


@rag_bp.route("/index", methods=["POST"])
def index_video():
    """
    Process a YouTube video and build the vector database.
    """

    data = request.get_json()

    video_url = data.get("video_urls", "").strip()

    try:

        pipeline = PipelineService()

        result = pipeline.process_video(
            video_url
        )

        return jsonify(
            {
                "success": True,
                "message": "Video processed successfully.",
                "video_id": result["video_id"],
                "chunks": result["chunks"]
            }
        )

    except Exception as error:

        return jsonify(
            {
                "success": False,
                "message": str(error)
            }
        ), 400
        
@rag_bp.route("/ask", methods=["POST"])
def ask_question():
    """
    Answer a question using the indexed YouTube transcript.
    """

    data = request.get_json()

    question = data.get(
        "question",
        ""
    ).strip()

    try:

        question_service = QuestionService()

        answer = question_service.ask(
            question
        )

        return jsonify(
            {
                "success": True,
                "answer": answer
            }
        )

    except Exception as error:

        return jsonify(
            {
                "success": False,
                "message": str(error)
            }
        ), 400
        