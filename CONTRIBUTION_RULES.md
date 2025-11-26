# 📋 PHAM Contribution Rules

## The 6% Maximum Contribution Rule

**Official Declaration:** *Author contribution shall never exceed 6% of total value distribution.*

---

## 🎯 Core Rule

### Rule #1: 6% Hard Cap
```
IF calculated_contribution > 6%:
    author_share = 6%
    excess = calculated_contribution - 6%
    redistribute(excess, to="community")
ELSE:
    author_share = calculated_contribution
```

**Simple:** You can receive **up to 6%**, never more.

---

## 🧮 How Contribution is Calculated

### PHAM Scoring System

PHAM uses 4 signals to measure contribution:

#### 1. **Byte Signal** (30% weight)
```python
byte_score = len(code_bytes) / reference_size
# Measures raw code volume
```

#### 2. **Text Signal** (20% weight)
```python
text_score = len(code_text.strip()) / reference_text_length
# Measures meaningful text content
```

#### 3. **AST Signal** (25% weight)
```python
ast_score = complexity(ast_tree) / reference_complexity
# Measures structural complexity
```

#### 4. **Exec Signal** (25% weight)
```python
exec_score = executability_check(code)
# Measures if code actually runs
```

### Final Score
```python
contribution_score = average(byte_score, text_score, ast_score, exec_score)
# Ranges from 0.0 to 1.0 (0% to 100%)
```

### Grade Assignment
```python
if score >= 0.9999:    grade = "A_ULTRA"
elif score >= 0.95:    grade = "A_HIGH"
elif score >= 0.90:    grade = "A"
elif score >= 0.85:    grade = "B+"
# ... and so on
```

---

## 📊 Distribution Model

### Example: 10,000 Token Pool

**Scenario 1: My score = 8%**
```
Calculated:      8%  (800 tokens)
Capped at:       6%  (600 tokens) ← I receive this
Excess:          2%  (200 tokens) → Community pool
Remaining:      94% (9,400 tokens) → Ecosystem
```

**Scenario 2: My score = 3%**
```
Calculated:      3%  (300 tokens)
Capped at:       6%  (not reached)
I receive:       3%  (300 tokens) ← Actual contribution
Remaining:      97% (9,700 tokens) → Ecosystem
```

---

## 🌐 Community Redistribution

### When excess occurs (contribution > 6%):

1. **Immediate Contributors** (40% of excess)
   - Code reviewers
   - Bug reporters
   - Documentation writers
   - Testers

2. **Ecosystem Fund** (30% of excess)
   - Open source dependencies
   - Infrastructure costs
   - Community events
   - Educational grants

3. **User Rewards** (20% of excess)
   - Early adopters
   - Active users
   - Content creators
   - Evangelists

4. **Future Reserve** (10% of excess)
   - Long-term sustainability
   - Emergency fund
   - Major upgrades
   - Crisis response

---

## 🔐 Enforcement Mechanism

### Blockchain-Based Tracking

Every PHAM signature creates a chain:
```json
{
  "block": {
    "index": 1,
    "author": "GNJz",
    "score": 0.9998,
    "grade": "A_HIGH",
    "max_claim": "6%",
    "timestamp": "2025-11-26T..."
  }
}
```

### Smart Contract (Future Integration)
```solidity
contract PHAMDistribution {
    uint256 constant MAX_AUTHOR_SHARE = 6; // 6%
    
    function distribute(address author, uint256 score) public {
        uint256 authorShare = min(score, MAX_AUTHOR_SHARE);
        uint256 communityShare = 100 - authorShare;
        
        transfer(author, authorShare);
        transfer(communityPool, communityShare);
        
        emit ContributionCapped(author, score, authorShare);
    }
}
```

---

## 📜 Legal Framework

### Binding Declaration

By using PHAM Blockchain, the author declares:

1. **Voluntary Cap:** I voluntarily limit my share to 6%.
2. **Irrevocable:** This limit cannot be changed retroactively.
3. **Transparent:** All calculations are public and verifiable.
4. **Perpetual:** This applies to all future value derived from the code.

### License Integration

PHAM works with existing licenses:
- **MIT License:** Still applies to usage rights
- **6% Rule:** Applies only to financial/value distribution
- **Separate Concerns:** Code freedom ≠ Value greed

---

## 🎯 Implementation Examples

### Example 1: Single File Contribution

```bash
# Sign your code
python pham_sign.py mycode.py \
  --author "GNJz" \
  --desc "Awesome feature implementation"

# Output:
# Score: 0.92 (92% contribution)
# Grade: A
# Your cap: 6% (you receive 6%, not 92%)
# Excess: 86% → redistributed to community
```

### Example 2: Project with Multiple Contributors

```bash
# Author 1 (GNJz): 10% calculated → receives 6%
# Author 2 (Alice): 8% calculated → receives 6%
# Author 3 (Bob): 3% calculated → receives 3%
# Total claimed: 15%
# Community pool: 85% (including excesses from A1, A2)
```

### Example 3: Long-term Project

```bash
# Year 1: Project generates 100 tokens
#   GNJz receives: 6 tokens (6%)
#   Community: 94 tokens

# Year 5: Project generates 1,000,000 tokens
#   GNJz receives: 60,000 tokens (still 6%)
#   Community: 940,000 tokens

# ✅ As pie grows, 6% becomes substantial
# ✅ But community always gets the majority
```

---

## 🚀 Benefits of 6% Rule

### For Authors
✅ **Reputation:** Known as fair and trustworthy  
✅ **Long-term:** Sustainable ecosystem = lasting value  
✅ **Community:** Attracts best collaborators  
✅ **Peace of Mind:** No guilt about excessive profit

### For Community
✅ **Fair Share:** 94% goes to ecosystem  
✅ **Incentive:** Encourages participation  
✅ **Trust:** Transparent value distribution  
✅ **Growth:** Healthier ecosystem attracts more users

### For Ecosystem
✅ **Sustainability:** Anti-greed mechanism  
✅ **Scalability:** More contributors = more value  
✅ **Resilience:** Decentralized value distribution  
✅ **Innovation:** Fair rules encourage experimentation

---

## ⚠️ Edge Cases

### Case 1: Multiple Projects
**Q:** If I author 10 projects, do I get 6% from each?  
**A:** Yes, but each project is independent. 6% per project, not 6% total.

### Case 2: Collaboration
**Q:** What if I collaborate with others?  
**A:** Each contributor gets their own 6% cap. System calculates individual contributions.

### Case 3: Forking
**Q:** If someone forks my code, does my 6% still apply?  
**A:** Original chain remains valid. Fork creates new chain with new contributions.

### Case 4: Company Use
**Q:** If a company uses my code and makes billions?  
**A:** 6% of their specific usage value (if integrated with PHAM). Not 6% of their total revenue.

---

## 🔄 Updating the Rules

### Can the 6% Rule Change?

**Short answer:** No, not for existing signed code.

**Long answer:**
- Existing signatures: **Forever 6%**
- New signatures: Could adopt different caps (e.g., 5%, 8%)
- But GNJz's commitment: **Always 6% for all my code**

### Version Control
```
PHAM v1.0: 6% rule
PHAM v2.0: 6% rule (unchanged)
PHAM v3.0: 6% rule (commitment)
```

---

## 📊 Transparency Report

### Public Verification

Anyone can check compliance:
```bash
# View my contribution chains
python view_chains.py --author GNJz

# Output shows:
# - All signed files
# - Contribution scores
# - Grade assignments
# - 6% cap enforcement
```

### Audit Trail
```json
{
  "author": "GNJz",
  "total_signed_files": 50,
  "average_score": 0.94,
  "average_grade": "A_HIGH",
  "cap_enforced": "6% (always)",
  "total_excess_redistributed": "38%",
  "community_benefit": "massive"
}
```

---

## 🎓 Education & Adoption

### For New Contributors

**Want to adopt the 6% rule?**

1. Sign your code with PHAM
2. Declare 6% cap in your README
3. Implement distribution logic
4. Track via blockchain
5. Report transparently

### Template Declaration

```markdown
## 💎 Value Distribution

This project follows the **PHAM 6% Rule**:
- Author (me): Maximum 6% of any value generated
- Community: Minimum 94% redistributed
- Tracked via: PHAM Blockchain
- Verifiable at: [pham_chain_xxx.json]
```

---

## 🙏 Commitment Signature

**I, GNJz, hereby commit:**

- ✅ All my PHAM-signed code follows the 6% rule
- ✅ I will never claim more than 6% of value
- ✅ Excess contributions will be redistributed
- ✅ This commitment is permanent and public
- ✅ Enforced via blockchain transparency

**Signed:** GNJz  
**Date:** November 26, 2025  
**Blockchain:** PHAM Chain  
**Verification:** `python view_chains.py`

---

## 📚 References

- [PHILOSOPHY.md](PHILOSOPHY.md) - Why 6%?
- [docs/SCORING.md](docs/SCORING.md) - Technical scoring details
- [docs/USAGE.md](docs/USAGE.md) - How to sign your code
- [examples/](examples/) - Practical examples

---

**🌟 "6% is not a limit. It's a liberation." 🌟**

---

**License:** CC0 (Public Domain)  
**Author:** GNJz  
**Version:** 1.0.0  
**Date:** November 26, 2025

