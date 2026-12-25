
import time
import streamlit as st

from TechLens.config import (
    get_provider_names,
    get_model_names,
)
from TechLens.llm_client import generate_explanation


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="TechLens - Technical Concept Decoder",
    page_icon="🔍",
    layout="centered",
)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🔍 TechLens")

st.subheader("Your AI-powered Technical Concept Decoder")

st.write(
    "Ask any technical question and receive a structured explanation "
    "with practical examples, real-world usage and a knowledge check."
)

st.divider()


# --------------------------------------------------
# SIDEBAR CONFIGURATION
# --------------------------------------------------

with st.sidebar:

    st.header("AI Configuration")

    provider = st.selectbox(
        "Select AI Provider",
        get_provider_names(),
    )

    model_name = st.selectbox(
        "Select AI Model",
        get_model_names(provider),
    )

    learning_level = st.selectbox(
        "Learning Level",
        ["Beginner", "Intermediate", "Advanced"],
        index=1,
    )

    st.divider()

    st.write(f"**Provider:** {provider}")
    st.write(f"**Model:** {model_name}")


# --------------------------------------------------
# QUESTION INPUT
# --------------------------------------------------

st.header("Ask a Technical Question")

with st.form("technical_question_form"):

    question = st.text_area(
        "Enter your question",
        placeholder=(
            "Example: Explain dependency injection in ASP.NET Core "
            "with a practical C# example."
        ),
        height=130,
    )

    submitted = st.form_submit_button(
        "Generate Explanation",
        type="primary",
        use_container_width=True,
    )


# --------------------------------------------------
# GENERATE EXPLANATION
# --------------------------------------------------

if submitted:

    if not question.strip():

        st.warning("Please enter a technical question.")

    else:

        st.divider()

        st.subheader("Generating Your Explanation")

        start_time = time.perf_counter()

        try:

            with st.status(
                f"Connecting to {provider}...",
                expanded=True,
            ) as status:

                status.write(f"Selected model: {model_name}")

                status.write("Sending your technical question...")

                # Stream the response directly into Streamlit
                explanation = st.write_stream(
                    generate_explanation(
                        provider=provider,
                        model_name=model_name,
                        question=question.strip(),
                        learning_level=learning_level,
                    ),
                    cursor="▌",
                )

                elapsed_time = time.perf_counter() - start_time

                status.update(
                    label="Explanation generated successfully!",
                    state="complete",
                    expanded=False,
                )

            st.success("Your explanation is ready!")

            st.subheader("Technical Explanation")

            st.markdown(explanation)

            st.divider()

            st.caption(
                f"Provider: {provider} | "
                f"Model: {model_name} | "
                f"Generation time: {elapsed_time:.2f} seconds"
            )

        except Exception as error:

            st.error("Unable to generate your explanation.")

            st.write(str(error))


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "TechLens | Understand the concept. "
    "Learn the mechanism. Apply the knowledge."
)
