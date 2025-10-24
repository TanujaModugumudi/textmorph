
***

# 🤖TextMorph–Text Summarization and Paraphrasing 📝

A sleek, modern web application to summarize and paraphrase text using advanced NLP models with an intuitive Streamlit interface.

***

## 🖼️ App Preview


![TextMorph–Text Summarization and Paraphrasing Screenshot](assets/app_screenshot.png)

- **Abstractive & Extractive Summarization:** Choose your preferred style for concise and relevant summaries.
- **Easy Paraphrasing:** Generate multiple paraphrased versions instantly.
- **Summary Length Control:** Select summary length from short, medium to long.
- **Upload Support:** Upload `.txt` or `.pdf` files to summarize or paraphrase.
- **Copy & Download:** Copy results to clipboard or download as text files.
- **Responsive, Beautiful UI:** Pastel-themed, emoji-enhanced UI with smooth interactions.
- **Keyboard Shortcuts:** Quick actions with keyboard for faster usage.
- **Logging:** Activity logs saved automatically for monitoring and debugging.

***

## 🏗️ Project Structure

```
ProjectTextSummarization/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables with API keys (not committed)
├── README.md               # Project documentation and instructions
├── .gitignore              # Git ignore file for untracked files
├── pyproject.toml          # Python project config and dependency management
│
├── mvp/                    # Core NLP modules and pipelines
│   ├── mvp_pipeline.py
│   ├── extractive.py
│   ├── abstractive.py
│   ├── Paraphraser.py
│   ├── exception_handler.py
│   └── __init__.py
│
├── configuration/          # Configuration files and loaders
│   ├── config_loader.py
│   ├── config.yaml
│   └── __init__.py
│
├── logger/                 # Logging setup and config
│   ├── logging_config.py
│   └── __init__.py
│
└── assets/                 # Static assets like screenshots and images
    └── app_screenshot.png

```

***

## 🛠 Installation & Setup

1. **Clone the repo:**
   ```bash
   
   git clone https://github.com/yourusername/textmorph.git
   cd textmorph

   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add `.env` file in project root with your API keys:**
   ```
   HF_API_KEY=your_huggingface_api_key_here
   GROQ_API_KEY=your_groq_api_key_here  # optional
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

5. **Visit in your browser:** `http://localhost:8501`

***

## ⚙️ How to Use

- Select summarization method (Abstractive or Extractive) and length in the sidebar.
- Paste or upload your text file (.txt or .pdf).
- Click **Summarize** or **Paraphrase**.
- Copy the output text or download it for offline use.

***

## 📄 Supported Formats

- Input: Plain text or PDF documents.
- Output: Text summaries and paraphrases.

***

## 🧩 Dependencies

- Python 3.10+
- [streamlit](https://streamlit.io/)
- [transformers](https://huggingface.co/docs/transformers)
- [PyPDF2](https://pypi.org/project/PyPDF2/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [torch](https://pytorch.org/)

***

## 🛡 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) file for details.

***

## 🤝 Contribution

Contributions, issues, and feature requests are welcome! Please open an issue or pull request.

***

## 🙏 Acknowledgments

- Thanks to Hugging Face and GROQ for powerful NLP models.
- Streamlit for easy and beautiful web apps.
- Inspired by modern UI/UX design principles.

***

Enjoy effortless summarization & paraphrasing with this smart app! 🚀

***


