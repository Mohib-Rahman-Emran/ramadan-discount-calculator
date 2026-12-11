# MRE Calculator — Ramadan Student Fee Discount Calculator

A web and command-line Python calculator built by **Mohib Rahman Emran (MRE)** that computes a student's discounted monthly tuition in Afghanis (Afg) based on their financial situation during Ramadan.

## Live Web App
Test the calculator directly in your browser (no installation required):
**[Open MRE Calculator](https://streamlit.app)**

## How It Works
1. Enter the student's original monthly fee in `Afg`.
2. Select or enter the Ramadan discount percentage (`%`).
3. Automatically calculates the final payable fee and total savings using `(1 - discount / 100) * original_fee`.

## Project Files
* `app.py` — Interactive Streamlit web application
* `ramadan_discount.py` — Command-line Python script for terminal or IDLE
* `requirements.txt` — Dependencies for cloud deployment

## Run Locally (Command Line)
```bash
python ramadan_discount.py
