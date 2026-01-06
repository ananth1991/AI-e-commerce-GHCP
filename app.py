"""Streamlit UI implementing the minimalist corporate frontend.
Follows frontend-spec.md and frontend-mockups.md. UI shows fixed header/footer,
centered chat, left/right task bars, message bubbles, and ReAct traces.
"""
import streamlit as st
from typing import List, Dict
from ecommerce_agent_project.agent import ReActAgent

st.set_page_config(page_title="E‑commerce Support Agent", layout="wide")

# --- CSS (simple, injected) ---
CSS = """
<style>
/* Base page colors - ensure readable defaults */
html, body { margin:0; padding:0; background: #ffffff; color: #111; }
.app-header{position:fixed;top:0;left:0;right:0;height:96px;background:#ffffff;border-bottom:1px solid #e6e6e6;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:12px 16px;z-index:9999;color:#111}
.app-header .header-row{display:flex;align-items:center;gap:12px}
.header-title{font-size:20px;font-weight:800;margin:0}
.header-subtitle{font-size:12px;color:#666;margin:0}
.app-footer{position:fixed;bottom:0;left:0;right:0;height:72px;background:#ffffff;border-top:1px solid #e6e6e6;display:flex;align-items:center;padding:12px 16px;z-index:9999;color:#111}
/* Use margins instead of padding so Streamlit flow isn't clipped */
.app-main{overflow:auto}
.left-panel, .right-panel{height:100%;overflow:auto;padding:8px}
.chat-pane{display:flex;flex-direction:column;align-items:stretch;height:100%}
.chat-pane.theme-dark .bubble{color:#ddd}
.chat-pane.theme-dark .bubble.user{background:#063a66;color:#fff}
.chat-pane.theme-dark .bubble.agent{background:#1a1a1a;color:#ddd}
.messages{flex:1;overflow:auto;padding:12px}
.input-area{position:sticky;bottom:0;background:transparent;padding-top:8px}
.bubble{padding:12px;border-radius:12px;max-width:70%;margin-bottom:8px;color:#111}
.bubble.user{background:#E6F2FF;margin-left:auto;text-align:right;color:#012}
.bubble.agent{background:#F2F2F7;margin-right:auto;text-align:left;color:#111}
.trace{font-size:12px;color:#666;margin-top:6px}
.tool-row{display:flex;justify-content:space-between;align-items:center;padding:6px;border-bottom:1px solid #f2f2f2}
.tool-status{font-weight:600}
.sample-query{display:block;text-align:left;padding:8px;border-radius:6px;margin-bottom:6px;background:#f7f7f7}
/* Theme override when root gets 'theme-dark' class (server-side applied to .app-root) */
.app-root.theme-dark { background:#111; color:#ddd }
.app-root.theme-dark .app-header, .app-root.theme-dark .app-footer { background:#111; color:#ddd }
.app-root.theme-dark .bubble.user{background:#063a66;color:#fff}
.app-root.theme-dark .bubble.agent{background:#1a1a1a;color:#ddd}

/* Ensure header sits above any Streamlit injected elements */
.app-header{z-index:100000 !important; position:sticky; top:0}
.app-footer{z-index:100000 !important; position:sticky; bottom:0}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# --- Header ---
header_html = """
<div class="app-header">
  <div class="header-row">
    <!-- left icon -->
    <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M6 7v13h12V7H6z" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M9 7V6a3 3 0 016 0v1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>

    <div style="text-align:center;">
      <div class="header-title">E‑commerce Support Agent</div>
      <div class="header-subtitle">AI‑Powered Customer Support with LangChain</div>
    </div>

    <!-- right icon -->
    <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <path d="M7 7h13l-1.5 6.5a1 1 0 0 1-.98.75H9.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="10" cy="19" r="1" fill="currentColor"/>
      <circle cx="17" cy="19" r="1" fill="currentColor"/>
    </svg>
  </div>
</div>
"""
# Theme toggle (functional control)
if "dark" not in st.session_state:
    st.session_state.dark = False

col_h1, col_h2 = st.columns([1, 6])
with col_h2:
    # place theme toggle near top-right using a compact checkbox
    toggle = st.checkbox("Dark theme", value=st.session_state.dark)
    st.session_state.dark = toggle

# Render header (add theme class if dark)
header_class = "app-header theme-dark" if st.session_state.dark else "app-header"
header_html = header_html.replace('class="app-header"', f'class="{header_class}"')
st.markdown(header_html, unsafe_allow_html=True)


# --- Main layout ---
if "history" not in st.session_state:
    st.session_state.history: List[Dict] = []
if "input_text" not in st.session_state:
    st.session_state.input_text = ""
if "user_id" not in st.session_state:
    st.session_state.user_id = "U-1"

agent = ReActAgent()

with st.container():
    st.markdown('<div class="app-main">', unsafe_allow_html=True)
    left_col, center_col, right_col = st.columns([1, 6, 1])

    # Left: Tools & status
    with left_col:
        left_cls = 'left-panel theme-dark' if st.session_state.dark else 'left-panel'
        st.markdown(f'<div class="{left_cls}">', unsafe_allow_html=True)
        st.markdown("### Tools")
        tools = {
            "Order Service": "ok",
            "Product Search": "ok",
            "Pricing": "ok",
            "Payments": "down",
            "FAQ": "ok",
        }
        for name, status in tools.items():
            color = "green" if status == "ok" else ("orange" if status == "warn" else "red")
            st.markdown(f"<div class='tool-row'><div>{name}</div><div class='tool-status' style='color:{color}'>● {status}</div></div>", unsafe_allow_html=True)
        st.markdown("\n---\nDetect tool status is simulated for local dev.")
        st.markdown('</div>', unsafe_allow_html=True)

    # Center: Chat
    with center_col:
        chat_cls = 'chat-pane theme-dark' if st.session_state.dark else 'chat-pane'
        st.markdown(f'<div class="{chat_cls}">', unsafe_allow_html=True)
        messages_box = st.container()

        def render_messages():
            with messages_box:
                st.markdown('<div class="messages">', unsafe_allow_html=True)
                for m in st.session_state.history:
                    role = m.get("role")
                    text = m.get("text")
                    if role == "user":
                        st.markdown(f"<div class='bubble user'>{text}</div>", unsafe_allow_html=True)
                    else:
                        # agent message
                        st.markdown(f"<div class='bubble agent'>{text}</div>", unsafe_allow_html=True)
                        # show trace if exists
                        trace = m.get("trace", [])
                        if trace:
                            with st.expander("Show reasoning"):
                                for t in trace:
                                    ttype = t.get("type")
                                    ttext = t.get("text")
                                    st.markdown(f"<div class='trace'><strong>{ttype}:</strong> {ttext}</div>", unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

        render_messages()

        # Input area (sticky bottom)
        st.markdown('<div class="input-area">', unsafe_allow_html=True)
        with st.form(key="chat_form", clear_on_submit=False):
            input_text = st.text_area("Message", value=st.session_state.input_text, key="input_box", height=80, placeholder="Ask a question about orders, products, or returns...", label_visibility="hidden")
            col1, col2, col3 = st.columns([6, 1, 1])
            with col1:
                send = st.form_submit_button("Send")
            with col2:
                # Use form submit buttons (allowed inside forms) instead of st.button
                attach = st.form_submit_button("📎 Attach")
            with col3:
                confirm = st.form_submit_button("⚙️ Settings")

            if send and input_text.strip():
                # append user message
                st.session_state.history.append({"role": "user", "text": input_text.strip()})
                # send to agent (simple ReAct demo)
                res = agent.handle_message(st.session_state.user_id, input_text.strip())
                st.session_state.history.append({"role": "agent", "text": res.get("reply"), "trace": res.get("trace", [])})
                st.session_state.input_text = ""
                # re-render messages
                render_messages()
            elif attach:
                # Attachment flow is not implemented in demo; append a placeholder message
                st.session_state.history.append({"role": "user", "text": "📎 (attachment placeholder)"})
                # immediate feedback
                render_messages()
            elif confirm:
                # Settings placeholder
                st.session_state.history.append({"role": "user", "text": "⚙️ (settings placeholder)"})
                render_messages()
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Right: sample queries
    with right_col:
        right_cls = 'right-panel theme-dark' if st.session_state.dark else 'right-panel'
        st.markdown(f'<div class="{right_cls}">', unsafe_allow_html=True)
        st.markdown("### Sample queries")
        samples = [
            "Where is my order O-1001?",
            "Find me a blue t-shirt",
            "How do I return an item?",
            "Apply 20% discount to order O-1002",
        ]
        for s in samples:
            if st.button(s, key=f"sample_{s}"):
                st.session_state.input_text = s
                # auto-send when pressed
                st.session_state.history.append({"role": "user", "text": s})
                res = agent.handle_message(st.session_state.user_id, s)
                st.session_state.history.append({"role": "agent", "text": res.get("reply"), "trace": res.get("trace", [])})
                # Streamlit automatically reruns the script on interaction; explicit reruns are deprecated/removed
                # No explicit rerun call needed.
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Footer
    footer_class = 'app-footer theme-dark' if st.session_state.dark else 'app-footer'
    footer_html = """
<div class="app-footer">
  <div style="flex:1;">⚠️ This is a demo agent — responses may be suggestions. Use for testing only.</div>
  <div style="display:flex;gap:12px;align-items:center"> <a href='#'>Docs</a> <a href='#'>Support</a> <a href='#'>Privacy</a> </div>
</div>
"""
    footer_html = footer_html.replace('class="app-footer"', f'class="{footer_class}"')
    st.markdown(footer_html, unsafe_allow_html=True)

# Focus input on page load if possible
# Update: use the new API to set query params
try:
    st.query_params = {"dummy": str(len(st.session_state.history))}
except Exception:
    # Fallback for older Streamlit versions
    try:
        st.experimental_set_query_params(dummy=str(len(st.session_state.history)))
    except Exception:
        pass

