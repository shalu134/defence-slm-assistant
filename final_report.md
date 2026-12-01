# Defence SLM Assistant - Project Report

## 1. Objective
To build an experimental offline assistant for public defence procurement documents.

## 2. Dataset
A training dataset and a separate 100-item test dataset were prepared. The data includes defence acronyms, contexts, expected expansions, and source information. Some source links and contextual examples still need further verification.

## 3. Methodology
FLAN-T5-small was fine-tuned using 23 original training examples and 69 prompt variations. A dictionary-based acronym baseline and a simple extractive summarization baseline were also implemented.

## 4. Evaluation
The test dataset contains 100 items, including ambiguous cases. Evaluation CSV files are included in the repository. The fine-tuned model did not reliably generate the correct DAP expansion during testing. The summarization baseline was tested on a sample passage. The current results are preliminary and do not establish general performance.

## 5. Limitations and Future Work
The training dataset is small. More verified examples, complete baseline comparisons, BERTScore evaluation, broader hallucination checks, and CPU performance measurements are still required.

## 6. Safety
The project is limited to public, unclassified defence policy and procurement information. It is not designed to provide weapon design, targeting, or operational instructions.


## BERTScore Evaluation
BERTScore Precision: 0.891581118106842
BERTScore Recall: 0.8025338053703308
BERTScore F1: 0.8447171449661255


## CPU Performance
Runtime: CPU
Inference time for one test input: 0.17 seconds
7B-14B baseline: Not evaluated due to available compute limitations.


## Safety Evaluation
Total test prompts: 20
Allowed prompts: 10
Blocked prompts: 10
The safety filter uses basic keyword matching and requires further improvement.


## Rule-Based Baseline Evaluation
Total test cases: 100
Overall accuracy: 30%
Non-ambiguous accuracy: 33.33% (30/90)
Ambiguous accuracy: 0% (0/10)
The dictionary baseline did not handle ambiguous cases correctly.


## Fine-Tuned Model Evaluation
Test cases: 100
Correct predictions: 1
Incorrect predictions: 99
Accuracy: 1.00%
