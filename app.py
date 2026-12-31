"""Streamlit user interface. Run with: streamlit run app.py"""
import streamlit as st

import ai_engine
from document_handler import read_transcript
from youtube_handler import get_transcript

st.set_page_config(page_title="MediaMind AI", page_icon="🎧", layout="wide")
state = st.session_state
state.setdefault("transcript", "")
state.setdefault("results", {})  # saved AI results, so we don't call the API twice
state.setdefault("chat", [])


def load(text):
    """Store new content and clear everything made from the old one."""
    if text != state.transcript:
        state.transcript, state.results, state.chat = text, {}, []
        for i in range(5):
            state.pop(f"q{i}", None)


def run(key, tool):
    """Run a tool once and remember the result."""
    if key not in state.results:
        try:
            with st.spinner("Gemini is working..."):
                state.results[key] = tool(state.transcript)
        except RuntimeError as e:
            st.error(str(e))


def show_quiz(quiz):
    for i, q in enumerate(quiz):
        choice = st.radio(f"{i + 1}. {q.question}", range(4), index=None, key=f"q{i}",
                          format_func=lambda n: q.options[n])
        if choice is not None:
            correct = q.options[q.answer_index]
            if choice == q.answer_index:
                st.success(f"Correct. {q.explanation}")
            else:
                st.error(f"Answer: {correct}. {q.explanation}")


def show_analysis():
    if not state.transcript:
        return
    if len(state.transcript) > ai_engine.MAX_CHARS:
        st.warning("Long transcript: the AI only reads the first part of it.")
    with st.expander("Transcript"):
        st.text_area("Transcript", state.transcript, height=250, label_visibility="collapsed")
    tabs = st.tabs(["Summary", "Topics", "Quiz"])
    tools = [("summary", ai_engine.summarize_content),
             ("topics", ai_engine.extract_topics),
             ("quiz", ai_engine.generate_quiz)]
    for tab, (key, tool) in zip(tabs, tools):
        with tab:
            if st.button(f"Generate {key}", key=f"btn_{key}"):
                run(key, tool)
            if key in state.results:
                if key == "quiz":
                    show_quiz(state.results[key])
                else:
                    st.markdown(state.results[key])


page = st.sidebar.radio("MediaMind AI", [
    "Home", "Analyze YouTube Video", "Analyze Podcast Transcript", "Chat with Content"])
st.sidebar.caption("Content loaded" if state.transcript else "No content loaded yet")

if page == "Home":
    st.title("MediaMind AI")
    st.write("Understand long videos and podcasts faster.")
    a, b, c = st.columns(3)
    a.info("**1. Add content**\n\nPaste a YouTube link or upload a transcript.")
    b.info("**2. Analyze**\n\nGet a summary, topics and a quiz.")
    c.info("**3. Ask**\n\nChat about what was said.")

elif page == "Analyze YouTube Video":
    st.title(page)
    url = st.text_input("YouTube URL", placeholder="https://www.youtube.com/watch?v=...")
    if st.button("Get transcript", type="primary"):
        try:
            with st.spinner("Fetching captions..."):
                load(get_transcript(url))
            st.success("Transcript loaded.")
        except ValueError as e:
            st.error(str(e))
    show_analysis()

elif page == "Analyze Podcast Transcript":
    st.title(page)
    file = st.file_uploader("Upload a transcript", type=["txt", "pdf"])
    if st.button("Load transcript", type="primary"):
        if file is None:
            st.error("Choose a file first.")
        else:
            try:
                load(read_transcript(file))
                st.success("Transcript loaded.")
            except ValueError as e:
                st.error(str(e))
    show_analysis()

else:
    st.title(page)
    if not state.transcript:
        st.info("Load a video or transcript first.")
        st.stop()
    st.caption("Ask a question, or ask for a summary, topics or a quiz.")
    for role, text in state.chat:
        st.chat_message(role).markdown(text)
    request = st.chat_input("Ask about the content")
    if request is not None:
        if not request.strip():
            st.warning("Please type a question.")
            st.stop()
        st.chat_message("user").markdown(request)
        try:
            with st.spinner("Thinking..."):
                tool = ai_engine.choose_tool(request)  # Gemini picks the tool
                if tool == "answer_question":
                    reply = ai_engine.answer_question(state.transcript, request)
                else:
                    key = {"summarize_content": "summary", "extract_topics": "topics",
                           "generate_quiz": "quiz"}[tool]
                    if key not in state.results:
                        state.results[key] = getattr(ai_engine, tool)(state.transcript)
                    reply = state.results[key]
                    if key == "quiz":
                        reply = "\n\n".join(
                            f"**{i}. {q.question}**\n" + "".join(f"\n- {o}" for o in q.options)
                            + f"\n\nAnswer: {q.options[q.answer_index]}. {q.explanation}"
                            for i, q in enumerate(reply, 1))
            st.chat_message("assistant").markdown(reply)
            st.caption(f"Tool used: {tool}")
            state.chat += [("user", request), ("assistant", reply)]
        except RuntimeError as e:
            st.error(str(e))
