import streamlit as st
import pandas as pd
from news import get_sentiment_data

st.set_page_config(page_title="AI Sentiment Dashboard", page_icon="📰")

st.title("📰 AI News Sentiment Dashboard")
st.caption("Powered by NewsAPI + OpenAI — real headlines, real sentiment analysis")

topic = st.text_input("Enter a topic to analyse", value="technology")
count = st.slider("Number of headlines", min_value=5, max_value=20, value=10)

if st.button("🔍 Analyse Sentiment"):
    with st.spinner(f"Fetching and analysing {count} headlines about '{topic}'..."):
        results = get_sentiment_data(topic, count)

    if not results:
        st.warning("No headlines found. Try a different topic.")
    else:
        df = pd.DataFrame(results)

        st.subheader("📊 Sentiment Summary")
        counts = df["Sentiment"].value_counts()
        st.bar_chart(counts)

        col1, col2, col3 = st.columns(3)
        positive = len(df[df["Sentiment"] == "Positive"])
        negative = len(df[df["Sentiment"] == "Negative"])
        neutral  = len(df[df["Sentiment"] == "Neutral"])

        col1.metric("🟢 Positive", positive)
        col2.metric("🔴 Negative", negative)
        col3.metric("⚪ Neutral",  neutral)

        st.subheader("📰 Headlines")
        for _, row in df.iterrows():
            if row["Sentiment"] == "Positive":
                badge = "🟢 Positive"
            elif row["Sentiment"] == "Negative":
                badge = "🔴 Negative"
            else:
                badge = "⚪ Neutral"

            with st.expander(f"{badge} — {row['Headline']}"):
                st.write(f"**Source:** {row['Source']}")
                st.write(f"**Sentiment:** {row['Sentiment']}")
                st.markdown(f"[Read full article]({row['URL']})")
