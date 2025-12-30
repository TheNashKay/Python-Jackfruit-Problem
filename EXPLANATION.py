import csv  # Import the CSV module to read and write CSV files
import os   # Import the OS module for operating system dependent functionality (though not used in this specific script's core logic)

def load_movies(filename):
    """Loads movies from the CSV file, using system default encoding."""
    # Initialize an empty list to store the movie data
    movies = []
    # Open the specified CSV file in read mode with the system's default encoding
    with open(filename, newline='') as csvfile:
        # Create a DictReader object to read the CSV file as dictionaries
        reader = csv.DictReader(csvfile)
        # Iterate through each row (dictionary) in the CSV file
        for row in reader:
            # Create a dictionary for each movie, extracting data from the CSV row
            movie_info = {
                'movie_id': row.get('MOVIE ID ', '').strip(),  # Get the movie ID and remove leading/trailing spaces
                'title': row.get('TITLE', '').strip(),         # Get the title and remove leading/trailing spaces
                'genre': row.get('GENRE', '').strip(),         # Get the genre string
                'rating': row.get('IMDb RATING', '').strip(),  # Get the rating and remove leading/trailing spaces
                'year': row.get('YEAR OF RELEASE', '').strip(), # Get the release year and remove leading/trailing spaces
                'duration': row.get('DURATION', '').strip(),   # Get the duration and remove leading/trailing spaces
                'director': row.get('DIRECTOR', '').strip(),   # Get the director and remove leading/trailing spaces
                'description': row.get('DESCRIPTION', '').strip() # Get the description and remove leading/trailing spaces
            }
            # Split the genre string by '/' to create a list of genres
            # Handle potential extra spaces around the '/' separator
            genre_list = [g.strip() for g in movie_info['genre'].split('/')]
            # Replace the original genre string with the list of genres
            movie_info['genre'] = genre_list
            # Only add the movie to the list if the title is not empty
            if movie_info['title']:
                movies.append(movie_info) # Add the movie dictionary to the movies list
    return movies # Return the list of loaded movies

def display_movies(movies, watchlist): # Renamed from display_movies_with_menu
    """Displays all movies and secondary menu."""
    # Check if the movies list is empty
    if not movies: return
    # Print a header for the movie database display
    print("\n--- 🅼🅾🆅🅸🅴 🅳🅰🆃🅰🅱🅰🆂🅴 ---")
    # Print the header row with column names and formatting
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    # Print a separator line
    print("-" * 70)
    # Enumerate through the movies list, starting the index at 1
    for i, movie in enumerate(movies, start=1):
        # Safely get the movie title, defaulting to 'Unknown Title' if missing
        title = movie.get('title', 'Unknown Title')
        # Safely get the release year, defaulting to '????' if missing
        year = movie.get('year', '????')
        # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        # Safely get the rating, defaulting to '??.?' if missing
        rating = movie.get('rating', '??.?')
        # Truncate the title if it's too long for the display column
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        # Truncate the genre string if it's too long for the display column
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        # Print the movie details in a formatted row
        print(f"{i:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    # Print the total number of movies loaded
    print(f"\nTotal Movies Loaded: {len(movies)}")
    # Print a closing separator line
    print("----------------------------------------------------------------------")
    # Call the secondary menu function after displaying the movies
    should_return = secondary_menu(movies, watchlist)
    # Return the result from the secondary menu (True if user wants to go back to main menu)
    return should_return

def display_movies_by_genre(movies, watchlist):
    """Displays movies by genre, sorted by rating, and secondary menu."""
    # Check if the movies list is empty
    if not movies: return False
    # Create a set to store all unique genres found in the movies list
    all_genres = set()
    # Iterate through each movie to collect genres
    for movie in movies:
        # Safely get the genre list, defaulting to an empty list if missing
        genres = movie.get('genre', [])
        # Check if the retrieved value is indeed a list
        if isinstance(genres, list): all_genres.update(genres) # Add genres from the list to the set
        else: all_genres.add(genres) # If it's not a list, add the single value as a genre
    # Sort the set of genres alphabetically
    sorted_genres = sorted(all_genres)
    # Print a header for the available genres
    print("\n--- 🅰🆅🅰🅸🅻🅰🅱𝚕🅴 🅶🅴🅽🆁🅴🆂 ---")
    # Print each genre with its corresponding number
    for i, genre in enumerate(sorted_genres): print(f"{i+1}. {genre}")
    # Print a separator line
    print("-------------------------")
    # Check if no genres were found
    if not sorted_genres: return False
    try:
        # Prompt the user to enter the number of the genre they want to view
        choice = int(input(f"\nEnter genre number (1-{len(sorted_genres)}): ").strip()) - 1
        # Validate if the entered number is within the valid range
        if not (0 <= choice < len(sorted_genres)): raise ValueError
        # Get the selected genre from the sorted list
        selected_genre = sorted_genres[choice]
    except ValueError:
        # Print an error message if the input is invalid
        print("Invalid input or genre number.")
        return False

    # Create a list of movies that match the selected genre
    movies_in_genre = [m for m in movies if selected_genre in m.get('genre', [])]
    # Check if no movies were found for the selected genre
    if not movies_in_genre:
        print(f"\nNo movies found for genre '{selected_genre}'.")
        return False

    # Sort the filtered movies by their rating in descending order
    movies_in_genre.sort(key=lambda m: float(m.get('rating', '0')), reverse=True)

    # Print a header for the movies in the selected genre
    print(f"\n--- Movies in Genre: {selected_genre} (Sorted by IMDb Rating) ---")
    # Print the header row for the genre-specific list
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    # Print a separator line
    print("-" * 70)
    # Iterate through the sorted movies in the selected genre
    for movie in movies_in_genre:
        # Find the original 0-based index of this movie object in the main 'movies' list
        original_0_based_idx = movies.index(movie)
        # Convert the 0-based index to 1-based for display
        original_1_based_idx = original_0_based_idx + 1
        # Safely get the movie title, defaulting to 'Unknown Title' if missing
        title = movie.get('title', 'Unknown Title')
        # Safely get the release year, defaulting to '????' if missing
        year = movie.get('year', '????')
        # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        # Safely get the rating, defaulting to '??.?' if missing
        rating = movie.get('rating', '??.?')
        # Truncate the title if it's too long for the display column
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        # Truncate the genre string if it's too long for the display column
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        # Print the movie details in a formatted row, showing its original index from the main list
        print(f"{original_1_based_idx:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    # Print the total number of movies found in the selected genre
    print(f"\nTotal Movies in '{selected_genre}' Genre: {len(movies_in_genre)}")
    # Print a closing separator line
    print("----------------------------------------------------------------------")
    # Call the secondary menu function after displaying the movies
    should_return = secondary_menu(movies, watchlist)
    # Return the result from the secondary menu (True if user wants to go back to main menu)
    return should_return

def display_movies_by_language(movies, watchlist):
    """Displays movies by language, sorted by rating, and secondary menu."""
    # Check if the movies list is empty
    if not movies: return False
    # Create a set of unique language codes by taking the first two characters of each movie ID
    all_lang_codes = {movie.get('movie_id', '')[:2].upper() for movie in movies if len(movie.get('movie_id', '')) >= 2}
    # Simplified language mapping dictionary
    lang_map = {'EN': 'English', 'HI': 'Hindi', 'KA': 'Kannada', 'TA': 'Tamil', 'TE': 'Telugu', 'ML': 'Malayalam'}
    # Sort the language codes alphabetically
    sorted_codes = sorted(all_lang_codes)
    # Print a header for the available languages
    print("\n--- 🅰🆅🅰🅸🅻🅰🅱𝚕🅴 🅻🅰🅽𝚐🆄🅰🅶🅴🆂 ---")
    # Print each language code with its full name and corresponding number
    for i, code in enumerate(sorted_codes):
        name = lang_map.get(code, code) # Get the full name from the map, or use the code if not found
        print(f"{i+1}. {name} ({code})")
    # Print a separator line
    print("-------------------------")
    # Check if no language codes were found
    if not sorted_codes: return False
    try:
        # Prompt the user to enter the number of the language they want to view
        choice = int(input(f"\nEnter language number (1-{len(sorted_codes)}): ").strip()) - 1
        # Validate if the entered number is within the valid range
        if not (0 <= choice < len(sorted_codes)): raise ValueError
        # Get the selected language code from the sorted list
        selected_code = sorted_codes[choice]
    except ValueError:
        # Print an error message if the input is invalid
        print("Invalid input or language number.")
        return False

    # Create a list of movies that match the selected language code (ID starts with the code)
    movies_in_lang = [m for m in movies if m.get('movie_id', '').startswith(selected_code)]
    # Check if no movies were found for the selected language
    if not movies_in_lang:
        print(f"\nNo movies found for language '{selected_code}'.")
        return False

    # Sort the filtered movies by their rating in descending order
    movies_in_lang.sort(key=lambda m: float(m.get('rating', '0')), reverse=True)

    # Get the full name of the selected language for display
    selected_name = lang_map.get(selected_code, selected_code)
    # Print a header for the movies in the selected language
    print(f"\n--- Movies in Language: {selected_name} ({selected_code}) (Sorted by IMDb Rating) ---")
    # Print the header row for the language-specific list
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    # Print a separator line
    print("-" * 70)
    # Iterate through the sorted movies in the selected language
    for movie in movies_in_lang:
        # Find the original 0-based index of this movie object in the main 'movies' list
        original_0_based_idx = movies.index(movie)
        # Convert the 0-based index to 1-based for display
        original_1_based_idx = original_0_based_idx + 1
        # Safely get the movie title, defaulting to 'Unknown Title' if missing
        title = movie.get('title', 'Unknown Title')
        # Safely get the release year, defaulting to '????' if missing
        year = movie.get('year', '????')
        # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        # Safely get the rating, defaulting to '??.?' if missing
        rating = movie.get('rating', '??.?')
        # Truncate the title if it's too long for the display column
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        # Truncate the genre string if it's too long for the display column
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        # Print the movie details in a formatted row, showing its original index from the main list
        print(f"{original_1_based_idx:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    # Print the total number of movies found in the selected language
    print(f"\nTotal Movies in '{selected_name}' Language: {len(movies_in_lang)}")
    # Print a closing separator line
    print("----------------------------------------------------------------------")
    # Call the secondary menu function after displaying the movies
    should_return = secondary_menu(movies, watchlist)
    # Return the result from the secondary menu (True if user wants to go back to main menu)
    return should_return

def display_watchlist(watchlist, movies):
    """Displays the watchlist, most recent first."""
    # Check if the watchlist is empty
    if not watchlist:
        print("\nYour watchlist is empty.")
        return False
    # Print a header for the watchlist display
    print("\n--- 🆈🅾🆄🆁 🆆🅰🆃🅲🅷🅻🅸🆂🆃 (Most Recent First) ---")
    # Print the header row for the watchlist
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    # Print a separator line
    print("-" * 70)
    # Iterate through the watchlist in reverse order (most recent added are at the end of the list)
    for movie_tuple in reversed(watchlist):
        # Extract the 1-based index from the tuple (idx_1based, order_added)
        idx_1based = movie_tuple[0]
        # Convert the 1-based index to 0-based for internal list access
        movie_list_index = idx_1based - 1
        # Check if the index is valid for the movies list
        if 0 <= movie_list_index < len(movies):
            # Get the movie dictionary using the 0-based index
            movie = movies[movie_list_index]
            # Safely get the movie title, defaulting to 'Unknown Title' if missing
            title = movie.get('title', 'Unknown Title')
            # Safely get the release year, defaulting to '????' if missing
            year = movie.get('year', '????')
            # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
            genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
            # Safely get the rating, defaulting to '??.?' if missing
            rating = movie.get('rating', '??.?')
            # Truncate the title if it's too long for the display column
            formatted_title = (title[:27] + '...') if len(title) > 30 else title
            # Truncate the genre string if it's too long for the display column
            formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
            # Print the movie details in a formatted row
            print(f"{idx_1based:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
        else:
            # Print an error message if the index is out of range
            print(f"Invalid Index in Watchlist: {idx_1based} (out of range)")
    # Print a closing separator line
    print("----------------------------------------------------------------------")
    # Return False, indicating no need to return to the main menu from here
    return False

def display_movie_description(movies):
    """Displays movie details by index."""
    # Check if the movies list is empty
    if not movies: return False
    try:
        # Prompt the user to enter the index of the movie to view
        movie_index_str = input(f"\nEnter movie index (1-{len(movies)}): ").strip()
        # Convert the input string to an integer
        movie_index_1based = int(movie_index_str)
        # Validate if the entered index is within the valid range (1 to number of movies)
        if not (1 <= movie_index_1based <= len(movies)): raise ValueError
        # Get the movie dictionary using the 0-based index (subtract 1)
        selected_movie = movies[movie_index_1based - 1]
        # Safely get the movie title, defaulting to 'Unknown Title' if missing
        title = selected_movie.get('title', 'Unknown Title')
        # Safely get the release year, defaulting to '????' if missing
        year = selected_movie.get('year', '????')
        # Safely get the duration, defaulting to 'Unknown Duration' if missing
        duration = selected_movie.get('duration', 'Unknown Duration')
        # Safely get the director, defaulting to 'Unknown Director' if missing
        director = selected_movie.get('director', 'Unknown Director')
        # Safely get the rating, defaulting to '??.?' if missing
        rating = selected_movie.get('rating', '??.?')
        # Safely get the description, defaulting to 'No description available.' if missing
        description = selected_movie.get('description', 'No description available.')
        # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
        genre_str = "/".join(selected_movie.get('genre', ['Unknown Genre']))
        # Print a header for the movie details
        print(f"\n--- Details for '{title}' ---")
        # Print the genre
        print(f"Genre: {genre_str}")
        # Print the IMDb rating
        print(f"IMDb Rating: {rating}")
        # Print the year of release
        print(f"Year of Release: {year}")
        # Print the duration
        print(f"Duration: {duration}")
        # Print the director
        print(f"Director: {director}")
        # Print the description
        print(f"Description: {description}")
        # Print a closing separator line
        print("----------------------------------------------------------------------")
    except ValueError:
        # Print an error message if the input is invalid
        print("Invalid input. Please enter a number within the range.")
    # Return False, indicating no need to return to the main menu from here
    return False

def search_movies(movies, watchlist):
    """Searches movies by title using partial word matching and shows secondary menu."""
    # Check if the movies list is empty
    if not movies: return False
    # Prompt the user to enter the search term
    search_input = input("\nEnter title or words to search for (e.g., 'dark knight'): ").strip().lower()
    # Check if the search input is empty
    if not search_input: return False

    # Split the search input into individual words
    search_words = search_input.split()

    # Find movies where all search words are present in the title
    matching_movies = []
    for i, movie in enumerate(movies):
        # Get the movie title and convert it to lowercase for comparison
        title_lower = movie.get('title', '').lower()
        # Check if all words in the search input are present in the movie title
        if all(word in title_lower for word in search_words):
            # If all words are found, add the movie's index and dictionary to the matching list
            matching_movies.append((i, movie))

    # Check if no movies were found matching the search terms
    if not matching_movies:
        print(f"\nNo movies found matching all words: '{search_input}'.")
        return False

    # Print a header for the search results
    print(f"\n--- Search Results for '{search_input.capitalize()}' ---")
    # Print the header row for the search results
    print(f"{'Idx':<4} {'Title':<30} {'Year':<6} {'Genre':<20} {'Rating':<6}")
    # Print a separator line
    print("-" * 70)
    # Iterate through the matching movies
    for movie_0based_idx, movie in matching_movies:
        # Safely get the movie title, defaulting to 'Unknown Title' if missing
        title = movie.get('title', 'Unknown Title')
        # Safely get the release year, defaulting to '????' if missing
        year = movie.get('year', '????')
        # Join the genre list back into a string for display, defaulting to 'Unknown Genre' if missing
        genre_str = "/".join(movie.get('genre', ['Unknown Genre']))
        # Safely get the rating, defaulting to '??.?' if missing
        rating = movie.get('rating', '??.?')
        # Truncate the title if it's too long for the display column
        formatted_title = (title[:27] + '...') if len(title) > 30 else title
        # Truncate the genre string if it's too long for the display column
        formatted_genre = (genre_str[:17] + '...') if len(genre_str) > 20 else genre_str
        # Print the movie details in a formatted row, showing its original index (0-based + 1)
        print(f"{movie_0based_idx + 1:<4} {formatted_title:<30} {year:<6} {formatted_genre:<20} {rating:<6}")
    # Print the total number of matches found
    print(f"\nTotal Matches Found: {len(matching_movies)}")
    # Print a closing separator line
    print("----------------------------------------------------------------------")
    # Call the secondary menu function after displaying the search results
    should_return = secondary_menu(movies, watchlist)
    # Return the result from the secondary menu (True if user wants to go back to main menu)
    return should_return

def modify_watchlist(movies, watchlist):
    """Handles adding/removing movies from watchlist *without* displaying the full list."""
    # Check if the movies list is empty
    if not movies: return False
    try:
        # Prompt the user for input: indexes followed by 'a' or 'r'
        user_input = input(f"\nEnter INDEX(ES) (1-{len(movies)}) separated by SPACE, followed by 'a' to ADD and/or 'r' to REMOVE (e.g., '1 5 10 a' or '2 3 r' or '1 22 221 a 33 191 r'): ").strip()
        # Check if the input is empty
        if not user_input: return False

        # Split the input string into parts (indexes and action tokens)
        parts = user_input.split()
        # Check if there are fewer than 2 parts (index and action)
        if len(parts) < 2: raise ValueError

        # Find all action tokens ('a' or 'r') and their positions in the input
        action_positions = []
        for i, part in enumerate(parts):
            if part.lower() in ['a', 'r']:
                action_positions.append((i, part.lower()))

        # Check if no action tokens were found
        if not action_positions: raise ValueError("No 'a' or 'r' action token found in input.")

        # Initialize sets to store indexes for adding and removing
        add_indexes = set()
        remove_indexes = set()

        # Process each action token and the indexes associated with it
        for idx, (action_pos, action) in enumerate(action_positions):
            # Determine the starting position for the current action's indexes
            if idx == 0:
                # For the first action token, start from the beginning of the input
                start_pos = 0
            else:
                # For subsequent action tokens, start after the previous action token
                start_pos = action_positions[idx - 1][0] + 1

            # The end position is up to (but not including) the current action token
            end_pos = action_pos

            # Extract the indexes for the current action
            current_action_indexes = []
            for j in range(start_pos, end_pos):
                # Convert the part to an integer index
                idx_int = int(parts[j])
                # Validate if the index is within the valid range (1 to number of movies)
                if not (1 <= idx_int <= len(movies)): raise ValueError
                # Add the validated index to the temporary list for this action
                current_action_indexes.append(idx_int)

            # Assign the extracted indexes to the correct set based on the action ('a' or 'r')
            if action == 'a':
                add_indexes.update(current_action_indexes)
            elif action == 'r':
                remove_indexes.update(current_action_indexes)

        # Perform the add operations if there are indexes to add
        if add_indexes:
            added_count = 0
            for idx in add_indexes:
                # Check if the movie is already in the watchlist (using the index part of the tuple)
                if not any(t[0] == idx for t in watchlist):
                    # If not already in the watchlist, add it as a tuple (index, order_added)
                    watchlist.append((idx, len(watchlist)))
                    added_count += 1
            # Print the number of movies successfully added
            print(f"Attempted to add {added_count} new movie(s) to your watchlist.")

        # Perform the remove operations if there are indexes to remove
        if remove_indexes:
            original_watchlist_len = len(watchlist)
            # Filter the watchlist to remove items whose index matches any in remove_indexes
            watchlist[:] = [item for item in watchlist if item[0] not in remove_indexes]
            # Calculate how many items were actually removed
            removed_count = original_watchlist_len - len(watchlist)
            # Print the number of movies successfully removed
            print(f"Attempted to remove {removed_count} movie(s) from your watchlist.")

    except ValueError as e:
        # Print an error message if the input format is invalid or an index is out of range
        print(f"Invalid input format or index out of range. Error: {e}")
    # Return False, indicating no need to return to the main menu from here
    return False

def sorting_menu(movies, watchlist):
    """Displays the sorting submenu."""
    # Loop until the user chooses to return to the main menu
    while True:
        # Print the options for the sorting submenu
        print("\nSorting Menu:")
        print("1. Sort by Genre")
        print("2. Sort by Language")
        print("3. Return to Main Menu")
        # Get the user's choice
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            # If user chooses 1, call the function to display movies by genre
            should_return = display_movies_by_genre(movies, watchlist)
            # If the called function signals to return to main, print message and return True
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '2':
            # If user chooses 2, call the function to display movies by language
            should_return = display_movies_by_language(movies, watchlist)
            # If the called function signals to return to main, print message and return True
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '3':
            # If user chooses 3, print message and return True to go back to main menu
            print("Returning to Main Menu...")
            return True # Signal to caller (main) to break
        else:
            # If the input is invalid, print an error message
            print("Invalid choice. Please enter 1, 2, or 3.")

def watchlist_menu(movies, watchlist):
    """Displays the watchlist submenu."""
    # Loop until the user chooses to return to the main menu
    while True:
        # Display the current watchlist
        display_watchlist(watchlist, movies)
        # Print the options for the watchlist submenu
        print("\nWatchlist Options:")
        print("1. Add/Remove Movies")
        print("2. Return to Main Menu")
        # Get the user's choice
        choice = input("Enter your choice (1-2): ").strip()
        if choice == '1':
            # If user chooses 1, call the function to modify the watchlist
            modify_watchlist(movies, watchlist)
            # After modifying, call the secondary menu
            should_return = secondary_menu(movies, watchlist)
            # If the secondary menu signals to return to main, print message and return True
            if should_return:
                print("Returning to Main Menu...")
                return True # Signal to caller (main) to break
        elif choice == '2':
            # If user chooses 2, print message and return True to go back to main menu
            print("Returning to Main Menu...")
            return True # Signal to caller (main) to break
        else:
            # If the input is invalid, print an error message
            print("Invalid choice. Please enter 1 or 2.")

def secondary_menu(movies, watchlist):
    """Displays the secondary menu. Returns True if user chose to return to main menu."""
    # Loop until the user chooses to return to the main menu
    while True:
        # Print the options for the secondary menu
        print("\nSecondary Menu:")
        print("1. View movie details by index")
        print("2. Watchlist Manager")
        print("3. Return to Main Menu")
        # Get the user's choice
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            # If user chooses 1, call the function to display movie description
            display_movie_description(movies)
        elif choice == '2':
            # If user chooses 2, call the watchlist submenu
            should_return = watchlist_menu(movies, watchlist) # Go to the watchlist submenu
            # If the watchlist submenu signals to return to main, return True
            if should_return:
                return True # Signal to caller to break
        elif choice == '3':
            # If user chooses 3, print message and return True to go back to main menu
            print("Returning to Main Menu...")
            return True # Signal to caller to break
        else:
            # If the input is invalid, print an error message
            print("Invalid choice. Please enter 1, 2, or 3.")
    # This line should theoretically not be reached due to the loop structure
    return False # Should not reach here

def main():
    # Define the filename of the CSV file containing the movie database
    filename = 'database.csv' # Or 'updated_database_ready.csv' depending on your file
    # Load the movies from the CSV file into a list
    movies = load_movies(filename)
    # Initialize an empty list to store the user's watchlist (stores tuples of (index, order_added))
    watchlist = [] # Initialize watchlist here

    # Print a welcome header
    print("\n【ＭＯＶＩＥ　ＷＡＴＣＨＬＩＳＴ　ＭＡＮＡＧＥＲ 】\n")
    # Print a welcome message with the number of loaded movies
    print(f"Welcome! Loaded {len(movies)} movies from the database.")

    # Main program loop - continues until the user chooses to exit
    while True:
        # Print the main menu options
        print("\nMain Menu:")
        print("1. View all movies")
        print("2. Sorting options")
        print("3. Search movie")
        print("4. Manage Watchlist")
        print("5. Exit")

        # Get the user's choice from the main menu
        choice = input("Enter your choice (1-5): ").strip()

        # Execute the corresponding function based on the user's choice
        if choice == '1':
            # If user chooses 1, display all movies and the secondary menu
            should_return = display_movies(movies, watchlist)
            # If the function called signals to return to main menu, continue the loop (re-display main menu)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '2':
            # If user chooses 2, display the sorting submenu
            should_return = sorting_menu(movies, watchlist)
            # If the submenu signals to return to main menu, continue the loop (re-display main menu)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '3':
            # If user chooses 3, display the search function and secondary menu
            should_return = search_movies(movies, watchlist)
            # If the function called signals to return to main menu, continue the loop (re-display main menu)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '4':
            # If user chooses 4, display the watchlist submenu
            should_return = watchlist_menu(movies, watchlist)
            # If the submenu signals to return to main menu, continue the loop (re-display main menu)
            if should_return:
                continue # This will re-display the main menu
        elif choice == '5':
            # If user chooses 5, print a goodbye message and break the main loop to exit
            print("Thank you for using the Movie Watchlist Manager. Goodbye! :-)")
            break
        else:
            # If the input is invalid, print an error message
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

# This block ensures that the main() function is only executed when this script is run directly
if __name__ == "__main__":
    main()