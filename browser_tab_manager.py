"""
Browser Tab Management System
-----------------------------
DSA Lab Project (console-based, no GUI)

Data structures used (both implemented from scratch):
  1. Doubly Linked List -> holds the open tabs (prev/next navigation, O(1) insert/delete)
  2. Stack (LIFO)       -> per-tab Back history, per-tab Forward history,
                           and the global "Recently Closed Tabs" list
"""


# ----------------------------------------------------------------------
# STACK  (LIFO)
# ----------------------------------------------------------------------
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def clear(self):
        self._items = []

    def to_list(self):
        """Top of the stack first (for display only)."""
        return list(reversed(self._items))


# ----------------------------------------------------------------------
# NODE of the Doubly Linked List  (one node = one browser tab)
# ----------------------------------------------------------------------
class TabNode:
    def __init__(self, tab_id, url="about:blank"):
        self.tab_id = tab_id
        self.url = url
        self.back_stack = Stack()      # pages visited before the current one
        self.forward_stack = Stack()   # pages we went "back" from
        self.prev = None
        self.next = None

    @property
    def title(self):
        if self.url == "about:blank":
            return "New Tab"
        text = self.url.replace("https://", "").replace("http://", "")
        return text.split("/")[0]


# ----------------------------------------------------------------------
# DOUBLY LINKED LIST  (collection of open tabs)
# ----------------------------------------------------------------------
class TabList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def append(self, node):
        """Insert a node at the end of the list - O(1)."""
        node.prev = self.tail
        node.next = None
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self.count += 1

    def remove(self, node):
        """Unlink a node from anywhere in the list - O(1)."""
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = None
        node.next = None
        self.count -= 1

    def find(self, tab_id):
        """Linear search by tab id - O(n)."""
        temp = self.head
        while temp:
            if temp.tab_id == tab_id:
                return temp
            temp = temp.next
        return None


# ----------------------------------------------------------------------
# BROWSER  (ties the two data structures together)
# ----------------------------------------------------------------------
class Browser:
    def __init__(self):
        self.tabs = TabList()
        self.current = None
        self.closed_tabs = Stack()   # recently closed tabs (last closed = top)
        self._next_id = 1
        self.new_tab()               # a browser always starts with one tab

    # ---- tab operations (Doubly Linked List) --------------------------
    def new_tab(self, url="about:blank"):
        node = TabNode(self._next_id, url)
        self._next_id += 1
        self.tabs.append(node)
        self.current = node
        print(f"[+] Opened Tab {node.tab_id} ({node.title})")

    def close_tab(self):
        if self.current is None:
            print("[!] No tab to close.")
            return
        node = self.current
        # decide which tab becomes active (right neighbour, else left)
        new_current = node.next if node.next else node.prev
        self.tabs.remove(node)
        self.closed_tabs.push(node)          # STACK: remember closed tab
        self.current = new_current
        print(f"[x] Closed Tab {node.tab_id} ({node.title})")
        if self.current is None:
            print("    All tabs closed. Open a new tab or reopen a closed one.")

    def reopen_closed_tab(self):
        node = self.closed_tabs.pop()        # STACK: pop last closed tab
        if node is None:
            print("[!] No recently closed tabs.")
            return
        self.tabs.append(node)
        self.current = node
        print(f"[<] Reopened Tab {node.tab_id} ({node.title})")

    def next_tab(self):
        if self.current is None:
            print("[!] No tabs open.")
            return
        self.current = self.current.next or self.tabs.head   # wrap around
        print(f"[>] Switched to Tab {self.current.tab_id} ({self.current.title})")

    def prev_tab(self):
        if self.current is None:
            print("[!] No tabs open.")
            return
        self.current = self.current.prev or self.tabs.tail   # wrap around
        print(f"[<] Switched to Tab {self.current.tab_id} ({self.current.title})")

    def switch_to(self, tab_id):
        node = self.tabs.find(tab_id)
        if node is None:
            print(f"[!] Tab {tab_id} not found.")
            return
        self.current = node
        print(f"[>] Switched to Tab {node.tab_id} ({node.title})")

    # ---- page navigation (Stack) --------------------------------------
    def visit(self, url):
        if self.current is None:
            print("[!] No tab open. Open a new tab first.")
            return
        tab = self.current
        if tab.url != "about:blank":
            tab.back_stack.push(tab.url)     # STACK: save page for Back
        tab.forward_stack.clear()            # new visit wipes Forward history
        tab.url = url
        print(f"[~] Tab {tab.tab_id} loaded: {url}")

    def back(self):
        if self.current is None:
            print("[!] No tab open.")
            return
        tab = self.current
        previous = tab.back_stack.pop()
        if previous is None:
            print("[!] No page to go back to.")
            return
        tab.forward_stack.push(tab.url)
        tab.url = previous
        print(f"[<-] Back to: {tab.url}")

    def forward(self):
        if self.current is None:
            print("[!] No tab open.")
            return
        tab = self.current
        nxt = tab.forward_stack.pop()
        if nxt is None:
            print("[!] No page to go forward to.")
            return
        tab.back_stack.push(tab.url)
        tab.url = nxt
        print(f"[->] Forward to: {tab.url}")

    # ---- display ------------------------------------------------------
    def show_tabs(self):
        if self.tabs.is_empty():
            print("\n(no open tabs)")
            return
        print("\n========== OPEN TABS ==========")
        temp = self.tabs.head
        while temp:
            marker = "-->" if temp is self.current else "   "
            print(f"{marker} [Tab {temp.tab_id}] {temp.title:<22} {temp.url}")
            temp = temp.next
        print(f"Total tabs: {self.tabs.count}")
        print("(--> marks the active tab)")

    def show_tabs_reverse(self):
        if self.tabs.is_empty():
            print("\n(no open tabs)")
            return
        print("\n===== OPEN TABS (right to left) =====")
        temp = self.tabs.tail
        while temp:
            print(f"[Tab {temp.tab_id}] {temp.title}")
            temp = temp.prev

    def show_history(self):
        if self.current is None:
            print("[!] No tab open.")
            return
        tab = self.current
        print(f"\n--- History of Tab {tab.tab_id} ---")
        print("Back stack (top first):")
        items = tab.back_stack.to_list()
        print("  " + ("\n  ".join(items) if items else "(empty)"))
        print(f"Current page: {tab.url}")
        print("Forward stack (top first):")
        items = tab.forward_stack.to_list()
        print("  " + ("\n  ".join(items) if items else "(empty)"))

    def show_closed(self):
        if self.closed_tabs.is_empty():
            print("\n(no recently closed tabs)")
            return
        print("\n--- Recently Closed Tabs (latest first) ---")
        for node in self.closed_tabs.to_list():
            print(f"  Tab {node.tab_id}: {node.url}")


# ----------------------------------------------------------------------
# CONSOLE MENU
# ----------------------------------------------------------------------
MENU = """
=========== BROWSER TAB MANAGER ===========
 1. New tab                 8. Go forward
 2. Close current tab       9. Show history of current tab
 3. Reopen closed tab      10. Show recently closed tabs
 4. Visit a URL            11. Show tabs (right to left)
 5. Next tab               12. Show all tabs
 6. Previous tab            0. Exit
 7. Go back                13. Switch to tab by ID
============================================"""


def main():
    browser = Browser()
    browser.show_tabs()

    while True:
        print(MENU)
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            url = input("URL (press Enter for blank tab): ").strip()
            browser.new_tab(url if url else "about:blank")
        elif choice == "2":
            browser.close_tab()
        elif choice == "3":
            browser.reopen_closed_tab()
        elif choice == "4":
            url = input("Enter URL: ").strip()
            if url:
                browser.visit(url)
            else:
                print("[!] URL cannot be empty.")
        elif choice == "5":
            browser.next_tab()
        elif choice == "6":
            browser.prev_tab()
        elif choice == "7":
            browser.back()
        elif choice == "8":
            browser.forward()
        elif choice == "9":
            browser.show_history()
        elif choice == "10":
            browser.show_closed()
        elif choice == "11":
            browser.show_tabs_reverse()
        elif choice == "12":
            browser.show_tabs()
        elif choice == "13":
            value = input("Enter tab ID: ").strip()
            if value.isdigit():
                browser.switch_to(int(value))
            else:
                print("[!] Please enter a valid number.")
        elif choice == "0":
            print("Closing browser. Goodbye!")
            break
        else:
            print("[!] Invalid choice. Try again.")

        if choice in {"1", "2", "3", "5", "6", "13"}:
            browser.show_tabs()


if __name__ == "__main__":
    main()
