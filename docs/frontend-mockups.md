# Frontend Visual Mockups — ASCII Art

Minimalist, corporate UI mockups (ASCII) matching the `frontend-spec.md`.

---

Header (fixed, narrow)
--------------------------------------------------------------------------------
| 🛍️  E‑commerce Support |  ● Online  |  [🌙 Dark] [🔒 Login] [⎋ Exit] [❓ Help] |
--------------------------------------------------------------------------------

Body (scrollable area between header & footer)

┌──────────────────────────┬────────────────────────────────────────────┬──────────────────────────┐
│ LEFT TOOLS (scrollable)  │                 CHAT AREA                  │ RIGHT SAMPLES (scroll)   │
│ ------------------------ │ ------------------------------------------ │ ------------------------ │
│ [●] Order Service  (ok)  │                                            │  [ ] "Where's my order"  │
│ [■] Product Search  (ok) │  ┌──────────────────────────────────────┐  │  [ ] "Return policy"     │
│ [▲] Pricing Service (ok) │  │ Agent: (Thought: check order status)  │  │  [ ] "Find blue t-shirt"│
│ [ ] Payments  (down)     │  │ Action: order_status({"order_id":...})│  │  [ ] "Apply discount"    │
│ [ ] FAQ  (ok)            │  │ Observation: {status: "shipped", ...}│  │  ...                     │
│  (scroll...)             │  │ -------------------------------------- │  │ (scroll...)              │
│                          │  │ User: "Where is my order O-1001?"    │  │                          │
│                          │  │                                          │  │                          │
│                          │  │ Agent ➜ "Your order shipped; ETA ..." │  │                          │
│                          │  └──────────────────────────────────────┘  │                          │
└──────────────────────────┴────────────────────────────────────────────┴──────────────────────────┘

Chat input (pinned to bottom of chat pane)
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│ [ Type your message...                                   ]  [ Send ]  [ 📎 Attach ]  [ ⚙️ ]    │
└───────────────────────────────────────────────────────────────────────────────────────────────┘

Footer (fixed, slightly broader)
--------------------------------------------------------------------------------
| ⚠️ Disclaimer: This is a demo agent — responses may be suggestions. | Docs | Support | Privacy |
--------------------------------------------------------------------------------

Notes & interactions
- Header & footer are fixed; the large middle area scrolls vertically.  
- Left/Right task bars have independent vertical scrolls.  
- Agent bubbles: left-aligned; User bubbles: right-aligned (different background colors).  
- Agent shows `Thought:` and `Action:` inline or collapsed inside an expander.  
- Sample queries on right inject text to input (or send on confirm).

Streamlit components mapping (brief)
- Header: `st.columns()` + `st.button()`/`st.image()` for icons; use CSS for fixed positioning.  
- Left/Right bars: `st.columns([1,6,1])` and `st.container()` for scrollable lists.  
- Chat messages: `st.container()` with `st.markdown()` (custom CSS bubbles) and `st.expander()` for traces.  
- Input: `st.form()` with `st.text_area()` + `st.form_submit_button()` pinned in chat container.

---

*Version 0.1 — concise ASCII visual mockups.*
