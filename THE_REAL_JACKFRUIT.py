import csv
import os

def load_movies(filename):
    """Loads movies from the CSV file, using system default encoding."""
    movies = []
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            movie_info = {
                'movie_id': row.get('MOVIE ID ', '').strip(),
                'title': row.get('TITLE', '').strip(),
                'genre': row.get('GENRE', '').strip(),
                'rating': row.get('IMDb RATING', '').strip(),
                'year': row.get('YEAR OF RELEASE', '').strip(),
                'duration': row.get('DURATION', '').strip(),
                'director': row.get('DIRECTOR', '').strip(),
                'description': row.get('DESCRIPTION', '').strip()
            }
            genre_list = [g.strip() for g in movie_info['genre'].split('/')]
            movie_info['genre'] = genre_list
            if movie_info['title']:
                movies.append(movie_info)
    return movies

def display_movies(movies, watchlist): # Renamed from display_movies_with_menu
    """Displays all movies and secondary menu."""
    if not movies: return
    print("\n--- Movie Database ---")
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    print("-" * 70)
    for i, movie in enumerate(movies, start=1):
        title = movie.get('title', 'Unknown Title')
        year = movie.get('year', '????')
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        rating = movie.get('rating', '??.?')
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        print(f"{i:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    print(f"\nTotal Movies Loaded: {len(movies)}")
    print("----------------------------------------------------------------------")
    should_return = secondary_menu(movies, watchlist)
    return should_return

def display_movies_by_genre(movies, watchlist):
    """Displays movies by genre, sorted by rating, and secondary menu."""
    if not movies: return False
    all_genres = set()
    for movie in movies:
        genres = movie.get('genre', [])
        if isinstance(genres, list): all_genres.update(genres)
        else: all_genres.add(genres)
    sorted_genres = sorted(all_genres)
    print("\n--- Avilable Genres ---")
    for i, genre in enumerate(sorted_genres): print(f"{i+1}. {genre}")
    print("-------------------------")
    if not sorted_genres: return False
    try:
        choice = int(input(f"\nEnter genre number (1-{len(sorted_genres)}): ").strip()) - 1
        if not (0 <= choice < len(sorted_genres)): raise ValueError
        selected_genre = sorted_genres[choice]
    except ValueError:
        print("Invalid input or genre number.")
        return False

    movies_in_genre = [m for m in movies if selected_genre in m.get('genre', [])]
    if not movies_in_genre:
        print(f"\nNo movies found for genre '{selected_genre}'.")
        return False

    movies_in_genre.sort(key=lambda m: float(m.get('rating', '0')), reverse=True)

    print(f"\n--- Movies in Genre: {selected_genre} (Sorted by IMDb Rating) ---")
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    print("-" * 70)
    for movie in movies_in_genre:
        original_1_based_idx = movies.index(movie) + 1
        title = movie.get('title', 'Unknown Title')
        year = movie.get('year', '????')
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        rating = movie.get('rating', '??.?')
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        print(f"{original_1_based_idx:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    print(f"\nTotal Movies in '{selected_genre}' Genre: {len(movies_in_genre)}")
    print("----------------------------------------------------------------------")
    should_return = secondary_menu(movies, watchlist)
    return should_return

def display_movies_by_language(movies, watchlist):
    """Displays movies by language, sorted by rating, and secondary menu."""
    if not movies: return False
    all_lang_codes = {movie.get('movie_id', '')[:2].upper() for movie in movies if len(movie.get('movie_id', '')) >= 2}
    # Simplified language mapping
    lang_map = {'EN': 'English', 'HI': 'Hindi', 'KA': 'Kannada', 'TA': 'Tamil', 'TE': 'Telugu', 'ML': 'Malayalam'}
    sorted_codes = sorted(all_lang_codes)
    print("\n--- Available Languages ---")
    for i, code in enumerate(sorted_codes):
        name = lang_map.get(code, code)
        print(f"{i+1}. {name} ({code})")
    print("-------------------------")
    if not sorted_codes: return False
    try:
        choice = int(input(f"\nEnter language number (1-{len(sorted_codes)}): ").strip()) - 1
        if not (0 <= choice < len(sorted_codes)): raise ValueError
        selected_code = sorted_codes[choice]
    except ValueError:
        print("Invalid input or language number.")
        return False

    movies_in_lang = [m for m in movies if m.get('movie_id', '').startswith(selected_code)]
    if not movies_in_lang:
        print(f"\nNo movies found for language '{selected_code}'.")
        return False

    movies_in_lang.sort(key=lambda m: float(m.get('rating', '0')), reverse=True)

    selected_name = lang_map.get(selected_code, selected_code)
    print(f"\n--- Movies in Language: {selected_name} ({selected_code}) (Sorted by IMDb Rating) ---")
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    print("-" * 70)
    for movie in movies_in_lang:
        original_1_based_idx = movies.index(movie) + 1
        title = movie.get('title', 'Unknown Title')
        year = movie.get('year', '????')
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        rating = movie.get('rating', '??.?')
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        print(f"{original_1_based_idx:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    print(f"\nTotal Movies in '{selected_name}' Language: {len(movies_in_lang)}")
    print("----------------------------------------------------------------------")
    should_return = secondary_menu(movies, watchlist)
    return should_return

def display_watchlist(watchlist, movies):
    """Displays the watchlist, most recent first."""
    if not watchlist:
        print("\nYour watchlist is empty.")
        return False
    print("\n--- Your Watchlist (Most Recent First) ---")
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    print("-" * 70)
    for movie_tuple in reversed(watchlist):
        idx_1based = movie_tuple[0]
        movie_list_index = idx_1based - 1
        if 0 <= movie_list_index < len(movies):
            movie = movies[movie_list_index]
            title = movie.get('title', 'Unknown Title')
            year = movie.get('year', '????')
            genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
            rating = movie.get('rating', '??.?')
            formatted_title = (title[:27] + '...') if len(title) > 30 else title
            formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
            print(f"{idx_1based:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
        else:
            print(f"Invalid Index in Watchlist: {idx_1based} (out of range)")
    print("----------------------------------------------------------------------")
    return False # No need to return to main from here, just show options

def display_movie_description(movies):
    """Displays movie details by index."""
    if not movies: return False
    try:
        movie_index_str = input(f"\nEnter movie index (1-{len(movies)}): ").strip()
        movie_index_1based = int(movie_index_str)
        if not (1 <= movie_index_1based <= len(movies)): raise ValueError
        selected_movie = movies[movie_index_1based - 1]
        title = selected_movie.get('title', 'Unknown Title')
        year = selected_movie.get('year', '????')
        duration = selected_movie.get('duration', 'Unknown Duration')
        director = selected_movie.get('director', 'Unknown Director')
        rating = selected_movie.get('rating', '??.?')
        description = selected_movie.get('description', 'No description available.')
        genre_str = "/".join(selected_movie.get('genre', ['Unknown Genre']))
        print(f"\n--- Details for '{title}' ---")
        print(f"Genre: {genre_str}")
        print(f"IMDb Rating: {rating}")
        print(f"Year of Release: {year}")
        print(f"Duration: {duration}")
        print(f"Director: {director}")
        print(f"Description: {description}")
        print("----------------------------------------------------------------------")
    except ValueError:
        print("Invalid input. Please enter a number within the range.")
    return False

def search_movies(movies, watchlist):
    """Searches movies by title using partial word matching and shows secondary menu."""
    if not movies: return False
    search_input = input("\nEnter title or words to search for (e.g., 'dark knight'): ").strip().lower()
    if not search_input: return False

    # Split the search input into individual words
    search_words = search_input.split()

    # Find movies where all search words are present in the title
    matching_movies = []
    for i, movie in enumerate(movies):
        title_lower = movie.get('title', '').lower()
        # Check if all words in the search input are present in the movie title
        if all(word in title_lower for word in search_words):
            matching_movies.append((i, movie))

    if not matching_movies:
        print(f"\nNo movies found matching all words: '{search_input}'.")
        return False

    print(f"\n--- Search Results for '{search_input.capitalize()}' ---")
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    print("-" * 70)
    for movie_0based_idx, movie in matching_movies:
        title = movie.get('title', 'Unknown Title')
        year = movie.get('year', '????')
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        rating = movie.get('rating', '??.?')
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        print(f"{movie_0based_idx + 1:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    print(f"\nTotal Matches Found: {len(matching_movies)}")
    print("----------------------------------------------------------------------")
    should_return = secondary_menu(movies, watchlist)
    return should_return

def modify_watchlist(movies, watchlist):
    """Handles adding/removing movies from watchlist *without* displaying the full list."""
    if not movies: return False
    try:
        user_input = input(f"\nEnter INDEX(ES) (1-{len(movies)}) separated by SPACE, followed by 'a' to ADD and/or 'r' to REMOVE (e.g., '1 5 10 a' or '2 3 r' or '1 22 221 a 33 191 r'): ").strip()
        if not user_input: return False

        parts = user_input.split()
        if len(parts) < 2: raise ValueError

        # Find all action tokens and their positions
        action_positions = []
        for i, part in enumerate(parts):
            if part.lower() in ['a', 'r']:
                action_positions.append((i, part.lower()))

        if not action_positions: raise ValueError("No 'a' or 'r' action token found in input.")

        # Initialize sets for indexes to add/remove
        add_indexes = set()
        remove_indexes = set()

        # Process actions based on their position
        for idx, (action_pos, action) in enumerate(action_positions):
            # Determine the start index for this action's list of indexes
            if idx == 0:
                # First action token, indexes are from the beginning
                start_pos = 0
            else:
                # Subsequent action token, indexes are after the previous action token
                start_pos = action_positions[idx - 1][0] + 1
            
            # End index is up to (but not including) the current action token
            end_pos = action_pos

            # Extract the indexes for this action
            current_action_indexes = []
            for j in range(start_pos, end_pos):
                idx_int = int(parts[j])
                if not (1 <= idx_int <= len(movies)): raise ValueError
                current_action_indexes.append(idx_int)

            # Assign the extracted indexes to the correct set based on the action
            if action == 'a':
                add_indexes.update(current_action_indexes)
            elif action == 'r':
                remove_indexes.update(current_action_indexes)

        # Perform the operations
        if add_indexes:
            added_count = 0
            for idx in add_indexes:
                # Check if the movie is already in the watchlist using the index part of the tuple
                if not any(t[0] == idx for t in watchlist):
                    watchlist.append((idx, len(watchlist))) # Append tuple (index, order_added)
                    added_count += 1
            print(f"Attempted to add {added_count} new movie(s) to your watchlist.")

        if remove_indexes:
            original_watchlist_len = len(watchlist)
            # Filter the watchlist to remove items whose index matches any in remove_indexes
            watchlist[:] = [item for item in watchlist if item[0] not in remove_indexes]
            removed_count = original_watchlist_len - len(watchlist) # Count how many were actually removed
            print(f"Attempted to remove {removed_count} movie(s) from your watchlist.")

    except ValueError as e:
        print(f"Invalid input format or index out of range. Error: {e}")
    return False

def sorting_menu(movies, watchlist):
    """Displays the sorting submenu."""
    while True:
        print("\n𝚂𝙾𝚁𝚃𝙸𝙽𝙶 𝙼𝙴𝙽𝚄:")
        print("1. Sort by Genre")
        print("2. Sort by Language")
        print("3. Return to Main Menu")
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            should_return = display_movies_by_genre(movies, watchlist)
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '2':
            should_return = display_movies_by_language(movies, watchlist)
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '3':
            print("Returning to Main Menu...")
            return True # Signal to caller (main) to break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def watchlist_menu(movies, watchlist):
    """Displays the watchlist submenu."""
    while True:
        # Display the watchlist first when this menu is entered
        display_watchlist(watchlist, movies)
        print("\n𝚆𝙰𝚃𝙲𝙷𝙻𝙸𝚂𝚃 𝙼𝙴𝙽𝚄:")
        print("1. Add/Remove Movies")
        print("2. Return to Main Menu")
        choice = input("Enter your choice (1-2): ").strip()
        if choice == '1':
            modify_watchlist(movies, watchlist)
            # After modifying, show the secondary menu
            should_return = secondary_menu(movies, watchlist)
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '2':
            print("Returning to Main Menu...")
            return True # Signal to caller (main) to break
        else:
            print("Invalid choice. Please enter 1 or 2.")

def secondary_menu(movies, watchlist):
    """Displays the secondary menu. Returns True if user chose to return to main menu."""
    while True:
        print("\n𝚂𝙴𝙲𝙾𝙽𝙳𝙰𝚁𝚈 𝙼𝙴𝙽𝚄:")
        print("1. View movie details by index")
        print("2. Watchlist Manager")
        print("3. Return to Main Menu")
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            display_movie_description(movies)
        elif choice == '2':
            should_return = watchlist_menu(movies, watchlist) # Go to the watchlist submenu
            if should_return:
                return True # Signal to caller to break
        elif choice == '3':
            print("Returning to Main Menu...")
            return True # Signal to caller to break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
    return False # Should not reach here

def main():
    filename = 'database.csv' # Or 'updated_database_ready.csv' depending on your file
    movies = load_movies(filename)
    watchlist = [] # Initialize watchlist here

    print("\n【ＭＯＶＩＥ　ＷＡＴＣＨＬＩＳＴ　ＭＡＮＡＧＥＲ 】\n")
    print(f"Welcome! Loaded {len(movies)} movies from the database.")

    while True:
        print("\n𝙼𝙰𝙸𝙽 𝙼𝙴𝙽𝚄:")
        print("1. View all movies")
        print("2. Sorting options")
        print("3. Search movie")
        print("4. Manage Watchlist")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            should_return = display_movies(movies, watchlist)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '2':
            should_return = sorting_menu(movies, watchlist)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '3':
            should_return = search_movies(movies, watchlist)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '4':
            should_return = watchlist_menu(movies, watchlist)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '5':
            print("Thank you for using the Movie Watchlist Manager. Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

if __name__ == "__main__":
    main()