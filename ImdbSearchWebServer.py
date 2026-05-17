import streamlit as st
import requests

page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #BD4B4B;
}
</style>
"""
API_KEY = "8f23df22"

def search_movies():

    st.markdown(page_bg, unsafe_allow_html=True) #set the background color
    st.title("OphiRaz presents - Play IMDB 🍿") #Title
    query = st.text_input("Search for a Movie or TV Show:")

    if st.button("Search"): #creates button
        if query:
            url = f"https://www.omdbapi.com/?s={query}&apikey={API_KEY}"
            response = requests.get(url)
            data = response.json()

            if data.get("Response") == "True":
                movies = data.get("Search", [])
                for movie in movies:
                    # 1. Create two side-by-side columns
                    # The [1, 3] ratio means the text column is 3 times wider than the poster column
                    col1, col2 = st.columns([1, 3])

                    # 2. Put the poster in the first (left) column
                    with col1:
                        if movie.get('Poster') != "N/A":
                            st.image(movie['Poster'], use_container_width=True)
                        else:
                            # Optional: Show a placeholder if there is no poster
                            st.write("🎬 No Poster")

                    # 3. Put the clickable title and details in the second (right) column
                    with col2:
                        imdb_id = movie.get('imdbID')
                        imdb_link = f"https://www.playimdb.com/title/{imdb_id}/"

                        st.markdown(f"### [{movie['Title']}]({imdb_link})")
                        st.write(f"**Year:** {movie.get('Year', 'Unknown')}")
                        st.write(f"**Type:** {movie.get('Type', 'movie').capitalize()}")

                    # Add a clean dividing line under the whole block before the next movie
                    st.divider()
            else:
                st.error("No movies found. Try another search.")