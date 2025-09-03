import streamlit as st
import pandas as pd
import random

# --------------------------
# PAGE SETUP
# --------------------------
st.set_page_config(page_title="Genetics Learning App", layout="wide")
st.title("🧬 Genetics Learning App")
st.write("An interactive tool to explore Punnett squares, codons, quizzes, and genetic disorders.")

# --------------------------
# FEATURE 1: PUNNETT SQUARE CALCULATOR
# --------------------------
st.header("1️⃣ Punnett Square Calculator")

parent1 = st.text_input("Enter Parent 1 genotype (e.g., Aa):", "Aa")
parent2 = st.text_input("Enter Parent 2 genotype (e.g., Aa):", "Aa")

def punnett_square(p1, p2):
    if len(p1) != 2 or len(p2) != 2:
        return None
    offspring = []
    for a in p1:
        for b in p2:
            offspring.append("".join(sorted(a+b)))
    return offspring

if st.button("Calculate Punnett Square"):
    result = punnett_square(parent1, parent2)
    if result:
        df = pd.DataFrame({"Offspring": result})
        st.write(df.value_counts(normalize=True).mul(100).round(1).astype(str) + "%")
    else:
        st.error("Invalid genotypes. Use two-letter alleles like Aa, BB, etc.")

# --------------------------
# FEATURE 2: CODON → AMINO ACID TRANSLATOR
# --------------------------
st.header("2️⃣ Codon → Amino Acid Translator")

codon_table = {
    "AUG": "Methionine (Start)", "UUU": "Phenylalanine", "UUC": "Phenylalanine",
    "UUA": "Leucine", "UUG": "Leucine", "UAA": "Stop", "UAG": "Stop", "UGA": "Stop"
    # (You can expand this table with all codons if you want)
}

sequence = st.text_input("Enter mRNA sequence (e.g., AUGUUUUAA):", "AUGUUUUAA")

def translate(seq):
    amino_acids = []
    for i in range(0, len(seq), 3):
        codon = seq[i:i+3]
        if codon in codon_table:
            amino_acids.append(codon_table[codon])
    return amino_acids

if st.button("Translate Sequence"):
    amino_acids = translate(sequence.upper())
    st.write(" → ".join(amino_acids) if amino_acids else "No valid codons found.")

# --------------------------
# FEATURE 3: GENETICS QUIZ
# --------------------------
st.header("3️⃣ Genetics Quiz")

quiz_qs = [
    {
        "q": "What is the probability of getting a recessive trait (aa) if both parents are heterozygous (Aa)?",
        "options": ["25%", "50%", "75%", "100%"],
        "answer": "25%"
    },
    {
        "q": "Which codon signals the start of protein synthesis?",
        "options": ["UAA", "AUG", "UGA", "UAG"],
        "answer": "AUG"
    }
]

q = random.choice(quiz_qs)
st.write(q["q"])
choice = st.radio("Choose your answer:", q["options"])

if st.button("Check Answer"):
    if choice == q["answer"]:
        st.success("✅ Correct!")
    else:
        st.error(f"❌ Wrong. Correct answer is: {q['answer']}")

# --------------------------
# FEATURE 4: GENETIC DISORDERS REFERENCE
# --------------------------
st.header("4️⃣ Genetic Disorders Reference")

disorders = {
    "Cystic Fibrosis": {"Gene": "CFTR", "Inheritance": "Autosomal Recessive"},
    "Sickle Cell Anemia": {"Gene": "HBB", "Inheritance": "Autosomal Recessive"},
    "Huntington's Disease": {"Gene": "HTT", "Inheritance": "Autosomal Dominant"},
    "Hemophilia": {"Gene": "F8/F9", "Inheritance": "X-linked Recessive"}
}

disorder = st.selectbox("Choose a disorder:", list(disorders.keys()))
info = disorders[disorder]
st.write(f"**Gene:** {info['Gene']}")
st.write(f"**Inheritance Pattern:** {info['Inheritance']}")

# --------------------------
# END
# --------------------------
st.success("App Loaded Successfully! Explore the features above 👆")
