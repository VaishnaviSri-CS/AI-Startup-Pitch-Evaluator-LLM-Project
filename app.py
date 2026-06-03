import streamlit as st
from llm_engine import evaluate_startup

st.set_page_config(page_title="Startup Pitch Evaluator")

st.title("🚀 AI Startup Pitch Evaluator")

startup_name = st.text_input("Startup Name")
industry = st.text_input("Industry")
problem = st.text_area("Problem Statement")
solution = st.text_area("Solution")

if st.button("Evaluate Pitch"):

    with st.spinner("Analyzing Startup..."):

        result = evaluate_startup(
            startup_name,
            industry,
            problem,
            solution
        )

        st.subheader("📋 Evaluation Report")

        lines = result.split("\n")

        total_score = 0

        for line in lines:
            if "/10" in line:
                try:
                    score = int(line.split(":")[1].split("/")[0].strip())
                    total_score += score
                except:
                    pass

        st.metric("🏆 Overall Score", f"{total_score}/60")

        scores = {}

        for line in lines:
            if "/10" in line:
                try:
                    metric = line.split(":")[0].strip()
                    score = int(
                        line.split(":")[1]
                        .split("/")[0]
                        .strip()
                    )
                    scores[metric] = score
                except:
                    pass

        col1, col2, col3 = st.columns(3)

        metrics = list(scores.items())

        if len(metrics) >= 6:

            with col1:
                st.metric(metrics[0][0], metrics[0][1])
                st.metric(metrics[3][0], metrics[3][1])

            with col2:
                st.metric(metrics[1][0], metrics[1][1])
                st.metric(metrics[4][0], metrics[4][1])

            with col3:
                st.metric(metrics[2][0], metrics[2][1])
                st.metric(metrics[5][0], metrics[5][1])

        st.subheader("Detailed Report")
        st.text(result)