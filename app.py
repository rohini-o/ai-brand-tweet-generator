import streamlit as st

st.title("AI Brand Tweet Generator")

brand_name = st.text_input("Brand Name")
industry = st.text_input("Industry / Category")

objective = st.selectbox(
    "Campaign Objective",
    ["Engagement", "Promotion", "Awareness", "Product Launch"]
)

product_info = st.text_area("Describe the Brand Products")

if st.button("Generate Tweets"):

    st.subheader("Brand Voice Summary")

    if brand_name.lower() == "nike":
        tone = "Motivational and bold"
        audience = "Young athletes and fitness enthusiasts"
        theme = "Sports, performance, inspiration"

        tweets = [
            "Push harder today so tomorrow feels easy.",
            "Greatness starts where comfort zones end.",
            "Champions train when nobody is watching.",
            "Every step takes you closer to victory.",
            "Run your race and break your limits.",
            "Train with purpose. Win with confidence.",
            "Success starts with discipline.",
            "Your only competition is yesterday’s you.",
            "Make every move count.",
            "Just do it."
        ]

    elif brand_name.lower() == "netflix":
        tone = "Casual and humorous"
        audience = "Entertainment lovers and binge watchers"
        theme = "Movies, shows, binge watching"

        tweets = [
            "Just one episode… said every Netflix user ever.",
            "Weekend forecast: binge watching.",
            "Plot twist: you finished the whole season today.",
            "Snacks ready? The next episode is waiting.",
            "Sleep is temporary. Great shows are forever.",
            "Tonight’s plan: Netflix and chill.",
            "Some cliffhangers should be illegal.",
            "Binge responsibly… or not.",
            "Your couch misses you.",
            "Next episode starts in 5 seconds!"
        ]

    else:
        tone = "Friendly and engaging"
        audience = "General social media audience"
        theme = "Brand awareness and engagement"

        tweets = [
            f"Discover what makes {brand_name} unique.",
            f"Experience innovation with {brand_name}.",
            f"{brand_name} is here to make things better.",
            f"Stay tuned for exciting updates from {brand_name}.",
            f"Your journey with {brand_name} starts today.",
            f"Quality you can trust from {brand_name}.",
            f"{brand_name} believes in better experiences.",
            f"Join the growing community of {brand_name}.",
            f"Every day is better with {brand_name}.",
            f"Explore new possibilities with {brand_name}."
        ]

    st.write("Tone:", tone)
    st.write("Target Audience:", audience)
    st.write("Content Themes:", theme)

    st.subheader("Generated Tweets")

    for i, tweet in enumerate(tweets, 1):
        st.write(f"{i}. {tweet}")