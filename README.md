# DSA & Coding Practice

A collection of my Data Structures and Algorithms solutions, automatically synced from LeetCode and other coding platforms.

## 🎯 Goals
- Build strong problem-solving intuition and pattern recognition.
- Maintain a clean reference archive of optimal solutions with time/space complexity notes.
- Revisit tricky problems using spaced repetition before technical interviews.

---

## 🔁 Revision Tracker (Tricky Problems)
A quick log of problems that required hints, extra time, or specific edge-case handling.

| # | Problem | Pattern | Difficulty | Key Takeaway / Trick | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| 0042 | Trapping Rain Water | Two Pointers / DP | Hard | Track left/right max; water = `min(maxL, maxR) - height[i]` | 🔄 Revisit |
| 0206 | Reverse Linked List | Linked List | Easy | Save `nxt` before reversing `curr.next = prev`; return `prev` | ✅ Mastered |
| 0208 | Implement Trie | Trie / Design | Medium | Advance `curr` pointer before marking `is_end = True` | 🔄 Revisit |

---

## 📁 Repository Structure
- Each problem is stored in its own folder named `XXXX-problem-name/`.
- Inside each folder:
  - `README.md` — Full problem description, examples, and constraints.
  - Solution file (`.py` / `.cpp`) — Accepted code with complexity notes at the top.

---

## 🛠️ Setup & Sync
Solutions are automatically pushed to this repository upon submission using browser sync tools (such as **LeetHub** / **Traverse**).
