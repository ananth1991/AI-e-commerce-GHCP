# Frontend Design Specification — Minimalist Corporate (Streamlit)

**Purpose:** Minimal, corporate chat UI for the ReAct E‑commerce Customer Support Agent. Focus on clarity, auditability (agent thoughts/actions), and testability. Keep header/footer fixed; chat centered with left/right vertical task bars.

## Layout & Behavior 🧭
- **Header (fixed, narrow)**: left = app title; center = small status (online); right = icon buttons: Dark Theme toggle, Login, Exit, Help. Height ≈ 56px.
- **Footer (fixed, slightly broader)**: center-left = short *disclaimer*; center-right = helpful links (Docs, Support, Privacy). Height ≈ 72px.
- **Body** sits between header and footer and is **vertically scrollable** (use CSS to set height = calc(100vh - header - footer)).
- **Main content**: 3‑column layout (left task bar, chat area, right task bar). Chat area is centered; task bars have their own vertical scrolls.

## Chat area (center) 💬
- Chat container centered with max-width (e.g., 900–1100px).
- Messages rendered as **bubbles**:
  - **User**: right-aligned, background color e.g., #E6F2FF, text dark.
  - **Agent**: left-aligned, background color e.g., #F2F2F7, text dark.
- Each agent reply shows **Thought** and **Action** traces (compact):
  - Show `Thought:` in smaller italic text (muted color) above action or inside collapsible area.
  - Show `Action:` lines as labeled steps; show `Observation:` if present.
  - Allow expanding the full ReAct trace (use collapsible/expander).
- **Input area** pinned to bottom of chat pane: use a `st.form` with `st.text_input` and `st.form_submit_button`.
- On submit: append message to `st.session_state.history` and stream agent response (show incremental thoughts if streaming supported).

## Left task bar — Tools & Status ⚙️
- Vertical list of tools with availability badges (green/yellow/red). Each tool entry shows: icon, name, status, quick action button.
- Tools should be interactive (click to test/tool-run); clicking shows a small modal/detail panel in the chat or logs the action into the chat.
- Use the sidebar for a compact layout on small screens or a narrow column in main layout.

## Right task bar — Sample Queries & Quick Actions ✨
- Vertical list of canned/sample queries grouped by category (Orders, Returns, Product Search, Pricing).
- Each item is clickable (button); clicking injects the sample into input box (or sends it immediately if user confirms).
- Provide a search/filter box at top of this panel for quick discovery.

## Accessibility & UX 🧩
- Keyboard focus: input focused on load; support `Enter` to send and `Shift+Enter` for newline.
- Clear visual contrast for bubbles and buttons; accessible font sizes (≥14px) and aria labels for icons.
- Small animations for new message insertion (subtle fade/slide).

## Visual & Theming 🎨
- Minimal corporate palette: neutral background (#FFFFFF / #F7F8FA), primary accent (deep blue), muted neutrals for agent bubbles.
- **Dark theme toggle**: invert backgrounds and change bubble colors to muted dark tones.

## Streamlit components mapping 🧰
- Header: `st.columns()` for layout; `st.button()` or `st.checkbox()` for icons/actions; use `st.image()` for SVG icons. Use `st.markdown()` + CSS for fixed positioning.
- Footer: `st.markdown()` with links; `st.columns()` to layout disclaimer/links; CSS for fixed positioning.
- Main layout: `st.columns([1, 6, 1])` or `st.container()` inside `st.columns` to center chat.
- Left task bar: `st.sidebar` **or** left column with `st.markdown()` + `st.button()` / `st.checkbox()` per tool. Use `st.progress()` or colored badges via `st.markdown()` HTML for status.
- Chat window: `st.container()` to render message list; `st.markdown()` with custom CSS classes for bubble styling; `st.expander()` for agent thought/action traces.
- Right task bar: right column containing `st.text_input()` for filter and `st.button()` items for samples.
- Input box: `st.form()` containing `st.text_area()` or `st.text_input()` and `st.form_submit_button()`; store data in `st.session_state`.
- Modals / confirmation dialogs: use `st.modal` (or `st.session_state` + conditional container) for confirmation flows before destructive actions.

## Implementation notes (short) 🔧
- Use `st.session_state` for chat history, UI state (theme, login), and quick undo for sample queries.
- Inject minimal CSS with `st.markdown(..., unsafe_allow_html=True)` to implement fixed header/footer, scrollable regions, bubble styles and theme colors.
- Keep the trace output **compact** by default; show full trace in an `st.expander("Show reasoning")` to avoid clutter.
- Use streaming LLM responses when available to show incremental agent thoughts.

---

**Acceptance criteria:**
- Header & footer fixed; body vertically scrolls independently. ✅
- Chat centered, flanked by left & right scrollable task bars. ✅
- Message bubbles styled and distinct for user vs agent; agent traces visible and expandable. ✅
- Input pinned at bottom of chat pane, supports quick-send and sample injection. ✅

*Version 0.1 — concise frontend spec (Streamlit).*