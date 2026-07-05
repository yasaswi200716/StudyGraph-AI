import streamlit as st
import numpy as np

from pdf_processor import (
    extract_text,
    chunk_text
)

from embedding_model import (
    load_model
)

from vector_store import (
    create_faiss_index,
    search_chunks
)

from qa_engine import (
    answer_question
)

from topic_extractor import (
    extract_topics
)

from roadmap_generator import (
    generate_roadmap
)

from topic_graph import (
    create_topic_graph
)

from prerequisite_graph import (
    extract_prerequisites
)

from prerequisite_visualizer import (
    create_prerequisite_graph
)

from difficulty_estimator import (
    estimate_difficulty
)

from semester_planner import (
    generate_study_plan
)

st.title("StudyGraph AI")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    if "index" not in st.session_state:

        st.success("PDF Uploaded!")

        with st.spinner("Extracting text..."):

            text = extract_text(
                uploaded_file
            )

        st.session_state.text = text

        with st.spinner("Chunking text..."):

            chunks = chunk_text(
                text
            )

        st.write(
            "Number of chunks:",
            len(chunks)
        )

        model = load_model()

        with st.spinner(
                "Creating embeddings..."):

            embeddings = model.encode(
                chunks,
                show_progress_bar=True
            )

        embeddings = np.array(
            embeddings
        ).astype(
            "float32"
        )

        with st.spinner(
                "Building vector database..."):

            index = create_faiss_index(
                embeddings
            )

        st.session_state.index = index
        st.session_state.chunks = chunks

        st.success(
            "Knowledge base created!"
        )

    # -----------------------------
    # Question Answering
    # -----------------------------

    st.header(
        "Ask Questions"
    )

    question = st.text_input(
        "Ask a question"
    )

    if question:

        model = load_model()

        question_embedding = model.encode(
            [question]
        )

        question_embedding = np.array(
            question_embedding
        ).astype(
            "float32"
        )

        retrieved_chunks = search_chunks(
            question_embedding,
            st.session_state.index,
            st.session_state.chunks
        )

        context = "\n".join(
            retrieved_chunks
        )

        answer = answer_question(
            question,
            context
        )

        st.subheader(
            "Answer"
        )

        st.success(
            answer
        )

    # -----------------------------
    # Topic Extraction
    # -----------------------------

    st.header(
        "Topic Extraction"
    )

    if st.button(
            "Extract Topics"):

        topics = extract_topics(
            st.session_state.text
        )

        st.session_state.topics = topics

        st.subheader(
            "Topics Found"
        )

        st.write(
            topics
        )

        graph_html = create_topic_graph(
            topics
        )

        st.subheader(
            "Topic Graph"
        )

        st.components.v1.html(
            graph_html,
            height=700
        )

    # -----------------------------
    # Roadmap
    # -----------------------------

    if "topics" in st.session_state:

        st.header(
            "Study Roadmap"
        )

        known_topics = st.text_input(
            "Topics you already know"
        )

        if st.button(
                "Generate Roadmap"):

            roadmap = generate_roadmap(
                st.session_state.topics,
                known_topics
            )

            st.write(
                roadmap
            )

            # -------------------------
            # Prerequisites
            # -------------------------

            prereq_text = extract_prerequisites(
                st.session_state.topics
            )

            st.subheader(
                "Prerequisite Relationships"
            )

            st.write(
                prereq_text
            )

            prereq_graph = create_prerequisite_graph(
                prereq_text
            )

            st.subheader(
                "Prerequisite Graph"
            )

            st.components.v1.html(
                prereq_graph,
                height=800
            )

    # -----------------------------
    # Difficulty Estimation
    # -----------------------------

    if "topics" in st.session_state:

        st.header(
            "Difficulty Analysis"
        )

        if st.button(
                "Estimate Difficulty"):

            difficulty = estimate_difficulty(
                st.session_state.topics
            )

            st.write(
                difficulty
            )
    
    # -----------------------------
    # Semester Planner
    # -----------------------------

    if "topics" in st.session_state:

        st.header(
            "Semester Planner"
        )

        days_available = st.number_input(
            "Days Available",
            min_value=1,
            value=30
        )

        known_topics_plan = st.text_input(
            "Topics already known for planning"
        )

        if st.button(
                "Generate Study Plan"):

            with st.spinner(
                    "Creating personalized study plan..."):

                study_plan = generate_study_plan(
                    st.session_state.topics,
                    days_available,
                    known_topics_plan
                )

            st.subheader(
                "Personal Study Plan"
            )

            st.write(
                study_plan
            )