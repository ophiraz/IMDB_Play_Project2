import tkinter as tk
from tkinter import messagebox
import webbrowser
import requests  # Replaces cinemagoer

# Replace this with the free key you got in your email
API_KEY = "8f23df22"


def search_movies(event=None):
    """Fetches movie results from OMDb API based on the user's search query."""
    query = search_entry.get().strip()
    if not query:
        return

    results_listbox.delete(0, tk.END)
    results_listbox.insert(tk.END, "Searching via API... Please wait.")
    root.update()

    try:
        # Ask the API for the movie data
        url = f"http://www.omdbapi.com/?s={query}&apikey={API_KEY}"
        response = requests.get(url)
        data = response.json()

        results_listbox.delete(0, tk.END)
        global current_movie_results

        # OMDb returns Response="False" if no movies match the search
        if data.get("Response") == "False":
            results_listbox.insert(tk.END, "No movies found. Try another search.")
            current_movie_results = []
            return

        current_movie_results = data.get("Search", [])

        # Populate the listbox with the search results
        for movie in current_movie_results:
            title = movie.get('Title', 'Unknown Title')
            year = movie.get('Year', 'Unknown Year')
            kind = movie.get('Type', 'movie').capitalize()

            display_text = f"{title} ({year}) - {kind}"
            results_listbox.insert(tk.END, display_text)

    except Exception as e:
        results_listbox.delete(0, tk.END)
        messagebox.showerror("Error", f"Failed to connect to API: {e}")


def open_imdb_link(event):
    """Opens the selected movie's IMDb page in the default web browser."""
    selection = results_listbox.curselection()
    if not selection:
        return

    index = selection[0]

    # Ignore clicks if the list is empty or shows an error message
    if not current_movie_results or len(current_movie_results) <= index:
        return

    # The OMDb API provides the exact IMDb ID, so we can build the link directly
    selected_movie = current_movie_results[index]
    movie_id = selected_movie.get('imdbID')

    if movie_id:
        url = f"https://www.playimdb.com/title/{movie_id}/"
        webbrowser.open(url)


# --- GUI Setup ---
root = tk.Tk()
root.title("Interactive Movie Search (API Edition)")
root.geometry("500x400")
root.configure(padx=20, pady=20)

current_movie_results = []

title_label = tk.Label(root, text="Search for a Movie or TV Show:", font=("Arial", 12, "bold"))
title_label.pack(anchor="w", pady=(0, 5))

search_frame = tk.Frame(root)
search_frame.pack(fill="x", pady=(0, 15))

search_entry = tk.Entry(search_frame, font=("Arial", 12))
search_entry.pack(side="left", fill="x", expand=True, ipady=4)
search_entry.bind('<Return>', search_movies)

search_button = tk.Button(search_frame, text="Search", command=search_movies, bg="#f5c518", font=("Arial", 10, "bold"))
search_button.pack(side="right", padx=(10, 0), ipadx=10, ipady=2)

instructions = tk.Label(root, text="Double-click a result to open its IMDb page", font=("Arial", 9, "italic"),
                        fg="gray")
instructions.pack(anchor="w")

results_listbox = tk.Listbox(root, font=("Arial", 11), selectbackground="#f5c518", selectforeground="black")
results_listbox.pack(fill="both", expand=True, pady=(5, 0))

results_listbox.bind('<Double-Button-1>', open_imdb_link)

root.mainloop()