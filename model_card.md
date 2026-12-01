# Model Card: Defence Document Assistant

## Purpose
An experimental assistant for public, unclassified defence procurement information.

## Features
- Dictionary-based defence acronym expansion.
- Simple extractive document summarization.

## Model
- Base model: google/flan-t5-small
- Parameters: approximately 77 million
- Fine-tuning dataset: 23 original examples with 69 prompt variations.
- Training: 15 epochs, 525 steps.

## Limitations
The fine-tuned model did not reliably generate correct acronym expansions during testing. The demo therefore uses a dictionary-based baseline and a simple extractive summarizer. Further evaluation is required.

## Safety
The prototype is not intended for weapon design, targeting, operational guidance, or classified information.
