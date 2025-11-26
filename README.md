# 🔐 PHAM Blockchain

**P**roof of **H**onest **A**uthorship & **M**erit

A blockchain-based code contribution tracking and fair value distribution system.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/version-1.0.0-green.svg)](https://github.com/Qquarts/PHAM_Blockchain)

> 🌐 **Language:** [English](README.md) | [한국어 (Korean)](README_KR.md)

> 💎 **Core Philosophy:** [The 6% Rule](PHILOSOPHY.md) - *"My contribution shall never exceed 6% of total value."*

---

## 🌟 What is PHAM?

PHAM is a **transparent code contribution tracking system** that:

1. ✅ **Signs** your code with cryptographic blockchain
2. ✅ **Measures** your contribution objectively (4 signals)
3. ✅ **Grades** your work (A_ULTRA → F scale)
4. ✅ **Enforces** fair value distribution (6% author cap)
5. ✅ **Redistributes** excess value to community

**In short:** PHAM ensures **no one takes more than their fair share**.

---

## 🎯 The 6% Rule

### Core Principle

**"I voluntarily limit my share to maximum 6% of any value generated from my code."**

- If my contribution scores 10% → I receive **6%**, excess 4% goes to community
- If my contribution scores 3% → I receive **3%**, no excess
- **Always transparent, always fair**

See [PHILOSOPHY.md](PHILOSOPHY.md) for full explanation.

---

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/Qquarts/PHAM_Blockchain.git
cd PHAM_Blockchain

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Sign a single file
python pham_sign.py mycode.py \
  --author "GNJz" \
  --desc "Amazing feature implementation"

# Output:
# ✅ Signed: mycode.py
# 📊 Score: 0.9998 (A_HIGH)
# 💎 Your cap: 6%
# 📁 Chain: pham_chain_mycode.json
```

### View Blockchain

```bash
# View all chains
python view_chains.py

# View specific chain
python view_chains.py pham_chain_mycode.json

# Summary mode
python view_chains.py --summary
```

---

## 📊 How It Works

### 1. Code Signing

```python
from pham_sign import sign_contribution

result = sign_contribution(
    filepath="mycode.py",
    author="GNJz",
    description="New feature",
    grade_label="High-quality implementation"
)

print(f"Score: {result['score']}")  # 0.9998
print(f"Grade: {result['grade']}")  # A_HIGH
print(f"Cap: 6%")                   # Always 6% for GNJz
```

### 2. Contribution Scoring

PHAM uses **4 signals** to measure contribution:

| Signal | Weight | Measures |
|--------|--------|----------|
| **Byte** | 30% | Raw code volume |
| **Text** | 20% | Meaningful text content |
| **AST** | 25% | Structural complexity |
| **Exec** | 25% | Code executability |

**Final Score** = Average of 4 signals (0.0 ~ 1.0)

### 3. Grade Assignment

```
Score ≥ 0.9999  → A_ULTRA  (Ultra-perfect)
Score ≥ 0.95    → A_HIGH   (High-quality)
Score ≥ 0.90    → A        (Excellent)
Score ≥ 0.85    → B+       (Very Good)
Score ≥ 0.80    → B        (Good)
...
```

### 4. Value Distribution

```
Calculated Contribution: 12%
├─ Author Receives: 6% (capped)
└─ Community Gets: 94%
   ├─ Immediate Contributors: 40%
   ├─ Ecosystem Fund: 30%
   ├─ User Rewards: 20%
   └─ Future Reserve: 10%
```

---

## 🎯 Features

### ✅ Transparent Contribution Tracking
- Every signature creates an immutable blockchain record
- Full audit trail for all contributions
- Public verification available

### ✅ Fair Value Distribution
- 6% hard cap for original author
- Automatic redistribution of excess
- Community-first approach

### ✅ Multi-Signal Scoring
- Objective measurement via 4 independent signals
- Reduces gaming and manipulation
- Balances code quality, complexity, and functionality

### ✅ Blockchain Integrity
- SHA-256 hashing
- Chained blocks with previous hash
- Tamper-evident structure

### ✅ Easy Integration
- Simple Python API
- Command-line tools
- Batch processing support

---

## 📚 Documentation

### Core Documents
- **[PHILOSOPHY.md](PHILOSOPHY.md)** - Why 6%? The philosophy behind fair distribution
- **[CONTRIBUTION_RULES.md](CONTRIBUTION_RULES.md)** - Technical rules and enforcement
- **[docs/USAGE.md](docs/USAGE.md)** - Detailed usage guide
- **[docs/API.md](docs/API.md)** - Python API reference
- **[docs/SCORING.md](docs/SCORING.md)** - Scoring system explained

### Examples
- **[examples/basic_signing.py](examples/basic_signing.py)** - Simple signing example
- **[examples/batch_signing.py](examples/batch_signing.py)** - Batch processing
- **[examples/chain_verification.py](examples/chain_verification.py)** - Verify chains

---

## 🔬 Use Cases

### 1. Open Source Projects
```bash
# Sign all your project files
python pham_sign.py --batch src/*.py \
  --author "GNJz" \
  --desc "Project v1.0"

# Users can verify contributions
python view_chains.py --verify
```

### 2. Token Distribution (Future)
```python
# When project generates value (tokens, revenue)
distribute_value(
    total=100000,
    author="GNJz",
    author_cap=0.06  # 6% maximum
)
# GNJz gets: 6,000
# Community gets: 94,000
```

### 3. Research Publications
```bash
# Sign research code
python pham_sign.py analysis.py \
  --author "GNJz" \
  --desc "Novel algorithm for X"

# Include chain in supplementary materials
# Transparent contribution verification
```

### 4. Collaborative Development
```bash
# Multiple contributors
python pham_sign.py --author "Alice" featureA.py
python pham_sign.py --author "Bob" featureB.py
python pham_sign.py --author "GNJz" core.py

# Each gets their own 6% cap
# System tracks individual contributions
```

---

## 🎓 Philosophy

### The Problem: Greed in Tech

- **ICO scams:** Founders taking 80%+ of tokens
- **Pump & dump:** Early whales exploiting late investors
- **Closed source:** Hoarding value from community contributions
- **Unfair attribution:** Taking credit for others' work

### The Solution: PHAM + 6% Rule

- **Transparency:** All contributions public and verifiable
- **Fairness:** Hard cap prevents excessive greed
- **Community:** Majority of value goes to ecosystem
- **Sustainability:** Long-term thinking over quick profits

### The Vision

**"If every creator caps at 6%, the ecosystem thrives forever."**

---

## 📊 Real-World Impact

### Example: Successful Project

```
Year 1: Project generates 1,000 tokens
  GNJz receives: 60 tokens (6%)
  Community: 940 tokens (94%)

Year 5: Project generates 1,000,000 tokens
  GNJz receives: 60,000 tokens (still 6%)
  Community: 940,000 tokens (still 94%)
```

**Key insight:** As the pie grows, 6% becomes substantial - but community always gets the majority.

---

## 🛠️ Technical Details

### Blockchain Structure

```json
{
  "block": {
    "index": 1,
    "timestamp": "2025-11-26T12:00:00.000000",
    "author": "GNJz",
    "filename": "mycode.py",
    "description": "Feature X",
    "score": 0.9998,
    "grade": "A_HIGH",
    "label": "High-quality implementation",
    "previous_hash": "0" (genesis) or hash of previous block,
    "current_hash": "sha256(...)",
    "raw_bytes": "...",
    "raw_text": "..."
  }
}
```

### Security Features

- **SHA-256 Hashing:** Cryptographically secure
- **Chain Integrity:** Each block references previous
- **Tamper Detection:** Any modification breaks the chain
- **Public Verification:** Anyone can verify authenticity

---

## 🤝 Contributing

We welcome contributions! But remember:

1. **Sign your contributions** with PHAM
2. **Follow the 6% rule** (optional but encouraged)
3. **Be transparent** about your work
4. **Respect the community**

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

---

## 📜 License

**Code:** MIT License - Free to use, modify, distribute  
**Philosophy:** CC0 (Public Domain) - Freely share the 6% rule  
**Blockchain Data:** Public domain - Transparent and open

---

## 🙏 Author's Commitment

**I, GNJz, commit:**

1. ✅ All my PHAM-signed code follows the **6% rule**
2. ✅ I will **never claim more than 6%** of any value
3. ✅ **Excess contributions** will be redistributed to the community
4. ✅ This commitment is **permanent and irrevocable**
5. ✅ Enforced via **blockchain transparency**

**Signed:** GNJz  
**Date:** November 26, 2025  
**Chain:** `pham_chain_philosophy.json`

---

## 📧 Contact

- **GitHub:** [@Qquarts](https://github.com/Qquarts)
- **Project:** [PHAM_Blockchain](https://github.com/Qquarts/PHAM_Blockchain)
- **Philosophy:** Read [PHILOSOPHY.md](PHILOSOPHY.md)

---

## 🌟 Quotes

> *"The best code is not the one that takes the most, but the one that gives the most back."*  
> **— GNJz**

> *"6% is not a limit. It's a liberation from greed."*  
> **— PHAM Philosophy**

> *"When everyone caps at 6%, the 100% becomes infinite."*  
> **— Community Growth Principle**

---

**🔐 PHAM: Proof of Honest Authorship & Merit**

**💎 6% for me, 94% for us.**

---

Made with ❤️ and 🧠 by GNJz  
**Version:** 1.0.0  
**Date:** November 26, 2025

