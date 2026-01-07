# Modeling Human Decision-Making Under Uncertainty

## Overview

This project studies **how humans make decisions under uncertainty** using real behavioral data from multi-armed bandit experiments.

Rather than focusing on prediction alone, the goal is to **understand decision strategies**:
- How humans explore unknown options
- When they switch to exploitation
- Whether distinct decision-making styles exist across individuals

The project is structured like an academic research pipeline, emphasizing:
- Reproducibility
- Interpretability
- Behavioral insight over black-box accuracy

---

## Research Questions

1. **Do humans explore first and exploit later when facing uncertainty?**
2. **Are all humans similar decision-makers, or do distinct behavioral types exist?**
3. **Can unsupervised machine learning discover latent human decision styles?**

---

## Dataset

The analysis uses **real human behavioral data** from a multi-armed bandit experiment.

Each participant repeatedly chose between multiple options (arms), each associated with stochastic rewards. Over trials, participants learned from feedback and adapted their behavior.

### Why Multi-Armed Bandits?

Bandit tasks are a canonical framework for studying:
- Exploration vs exploitation
- Learning from reward feedback
- Bounded rationality in humans

They are widely used in:
- Behavioral economics
- Cognitive science
- Reinforcement learning research

---

## Methodology

### 1. Data Standardization

Raw experimental data was standardized into a common schema:

- `subject_id` – participant identifier  
- `trial` – trial index  
- `arm` – chosen option  
- `reward` – observed outcome  

Care was taken to correctly infer choices from datasets where arm selections were encoded across multiple columns — a common issue in real experimental data.

---

### 2. Measuring Exploration

A simple, interpretable definition of **exploration** was used:

> A decision is labeled as *exploration* if the chosen arm has **not been selected previously** by that subject.

This allows trial-by-trial analysis of how decision strategies evolve over time.

---

### 3. Exploratory Analysis

Key findings from exploratory data analysis:

- Humans exhibit **high exploration early** in the task
- Exploration rates **drop rapidly** after a small number of trials
- Behavior stabilizes into a largely **exploitative phase**

This produces a clear **exploration → exploitation transition**, consistent with decades of behavioral research.

---

### 4. Individual Differences

To study heterogeneity across participants, subject-level behavioral features were constructed:

- Exploration rate  
- Number of unique arms tried  
- Mean reward  
- Reward variability  

These features summarize each individual’s decision style.

---

### 5. Unsupervised Clustering

Using standardized subject-level features, **K-Means clustering (k=2)** was applied to identify latent behavioral groups.

The analysis revealed two broad decision-making styles:

- **Explorers**  
  - Higher exploration rates  
  - Try more unique options  
  - Slower to commit  

- **Exploiters**  
  - Rapid commitment to a single option  
  - Lower exploration  
  - More stable behavior  

Clusters were visualized using **PCA**, showing meaningful separation in decision space.

---

## Key Results

- Human decision-making under uncertainty is **not homogeneous**
- Exploration behavior varies substantially across individuals
- Unsupervised ML can recover **interpretable human decision styles**
- Human strategies differ from optimal reinforcement learning agents, suggesting heuristic-driven behavior

---

## Why This Project Matters

This project sits at the intersection of:

- Machine Learning  
- Behavioral Science  
- Reinforcement Learning  

It demonstrates how ML can be used **not just to predict behavior**, but to **understand humans**.

Applications include:
- Personalized recommendation systems
- Human-AI interaction design
- Behavioral modeling in finance, healthcare, and policy
- Cognitive modeling and AI alignment research

---

## Project Structure

