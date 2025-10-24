import os
import sys
from dotenv import load_dotenv

# ✅ Add parent folder (ProjectTextSummarization) to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# ✅ Import pipeline
from mvp.mvp_pipeline import SummarizationPipeline

# ✅ Load environment variables
load_dotenv()

HF_API_KEY = os.getenv("HF_API_KEY")

if not HF_API_KEY:
    print("⚠️ Please set HF_API_KEY in your .env file.")
else:
    print("🚀 Starting Summarization + Paraphrasing Test...\n")
    pipeline = SummarizationPipeline(HF_API_KEY)

    text = """
    Artificial Intelligence (AI) is transforming industries by automating repetitive tasks,
    improving efficiency, and enabling better decision-making across sectors such as healthcare,
    finance, and transportation.
    """

    # Abstractive Summary
    print("\n🧠 Abstractive Summary:\n", pipeline.summarize(text, method="abstractive"))

    # Extractive Summary
    print("\n📄 Extractive Summary:\n", pipeline.summarize(text, method="extractive"))

    # GROQ Paraphrasing
    print("\n✨ GROQ Paraphrasing Results:\n",
          pipeline.paraphrase("AI is transforming the world rapidly.", 3))

    # Status
    print("\n🔍 Module Status:\n", pipeline.get_status())
