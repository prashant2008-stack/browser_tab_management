# Browser Tab Management System

A console-based (no GUI) DSA Lab project in **Python** that simulates how a web browser manages its tabs and page history.

- **Author:** <Your Prashant chorasiya>
- **Roll No.:** <Your 25EACAD083>
- **Course:** B.Tech (AI & Data Science), DSA Lab
- **Language:** Python 3

---

## DSA Concepts Implemented

Both data structures are written **from scratch** (no built-in `deque`/`collections` used for the logic).

### 1. Doubly Linked List: the open tabs
Each node is one browser tab with `prev` and `next` pointers.

| Feature | How the linked list is used | Complexity |
|---|---|---|
| Open new tab | Insert node at tail | O(1) |
| Close tab | Unlink node from anywhere using `prev`/`next` | O(1) |
| Next / Previous tab | Follow `next` / `prev` pointer (wraps around head/tail) | O(1) |
| Switch to tab by ID | Traverse list and search | O(n) |
| Show tabs (left to right / right to left) | Traverse from head / from tail | O(n) |

A doubly linked list is used (instead of a singly one) because tabs must be navigable in **both directions** and a tab must be deleted in O(1) without searching for its previous node.

### 2. Stack (LIFO): history and closed tabs
| Stack | Purpose |
|---|---|
| `back_stack` (per tab) | Pages visited before the current page; `pop` on **Back** |
| `forward_stack` (per tab) | Pages we went back from; `pop` on **Forward** |
| `closed_tabs` (browser) | Recently closed tabs; last closed tab is reopened first |

Operations: `push`, `pop`, `peek`, `is_empty`, `size`, all O(1).

---

## Features

1. Open a new tab (blank or with a URL)
2. Close the current tab
3. Reopen the last closed tab (like Ctrl+Shift+T)
4. Visit a URL in the current tab
5. Move to next / previous tab
6. Switch to a tab by its ID
7. Back and Forward navigation within a tab
8. View history (back stack, current page, forward stack)
9. View recently closed tabs
10. Display all tabs, left to right or right to left

---

## How to Run

```bash
python browser_tab_manager.py
```

Requires Python 3.6 or above. No external libraries needed.

---

## Sample Run

```
Enter your choice: 4
Enter URL: google.com
[~] Tab 1 loaded: google.com

Enter your choice: 4
Enter URL: github.com
[~] Tab 1 loaded: github.com

Enter your choice: 7
[<-] Back to: google.com

Enter your choice: 1
URL (press Enter for blank tab): youtube.com
[+] Opened Tab 2 (youtube.com)

Enter your choice: 2
[x] Closed Tab 2 (youtube.com)

Enter your choice: 3
[<] Reopened Tab 2 (youtube.com)
```

---

## Project Structure

```
.
├── browser_tab_manager.py   # complete source code
└── README.md                # project documentation
```

---

## Code Structure

| Class | Role |
|---|---|
| `Stack` | Generic LIFO stack |
| `TabNode` | One tab: URL, back stack, forward stack, `prev`, `next` |
| `TabList` | Doubly linked list of tabs (append, remove, find) |
| `Browser` | Combines the list and stacks to provide all browser operations |

---

## Possible Future Improvements

- Save and restore tab session to a file
- Limit the maximum number of open tabs
- Pin tabs / move tabs left or right
- Bookmarks using another data structure (e.g. hash map)
