# defence-slm-assistant

#  Project Overview

This project is a Python-based Defence Document Assistant designed to help users with defence-related acronyms and document summarization.

# Features

1. Acronym Expansion: Provides the full form of selected defence acronyms.
2. Document Summarization: Generates short summaries of input documents.

# Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Hugging Face Transformers
- FLAN-T5-Small

# Project Structure

- "demo.py" – Main demonstration program.
- "data/" – Training and testing datasets.
- "src/" – Source code.
- "outputs/" – Evaluation results.
- "docs/" – Project documentation.

# How to Run

1. Download "demo.py".
2. Open it using Python.
3. Run the program.
4. Select option 1 for acronym expansion or option 2 for document summarization.

# Limitations

This is an experimental prototype. Acronym expansion currently uses a dictionary-based baseline, and summarization uses a simple extractive baseline. The fine-tuned model requires further evaluation.
Limitations

- The fine-tuned FLAN-T5-small model did not consistently generate correct acronym expansions.
- The 7B–14B model baseline was not evaluated due to limited computing resources.
- The safety filter uses basic keyword matching and requires further improvement.
- BERTScore and ROUGE results are preliminary and need evaluation on a larger dataset.
- CPU inference time was measured using a single test input and is not a full performance benchmark.
- The summarization component uses a simple extractive baseline.

# Safety

This project is intended for public, unclassified defence policy and procurement information only. It does not provide weapon-design, targeting, or operational guidance.

# Project Status

Prototype completed. Further testing and evaluation are required.
# trained model

download the trained model:
[https://drive.google.com/file/d/1pcNPqlxxFuCKLFPeYbfKxfm_0LL6k152/view?usp=sharing]
# project report

[Download Project Report (PDF)](./Defence_SLM_Project_Report.pdf)

#project demo video
download the project demo video
[https://drive.google.com/file/d/1aaV1JUKFtOI7iSnBy79sNpxCl6K69RxJ/view?usp=sharing]
