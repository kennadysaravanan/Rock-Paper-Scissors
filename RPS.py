# The player function should return a string: "R", "P", or "S"
# prev_play is the opponent's last move (empty string on first turn)

def player(prev_play, opponent_history=[]):
    if not prev_play:
        opponent_history.clear()
        opponent_history.append("")
    else:
        opponent_history.append(prev_play)

    # Ideal counter for each move
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}

    # For the first few moves, try to detect the opponent's pattern
    if len(opponent_history) <= 2:
        return 'R'

    # Strategy 1: Detect Quincy (plays R, R, P, P, S in a loop)
    # Quincy plays a fixed pattern regardless of opponent
    if len(opponent_history) >= 6:
        quincy_pattern = ["R", "R", "P", "P", "S"]
        matches_quincy = True
        for i in range(1, min(6, len(opponent_history))):
            expected = quincy_pattern[(i - 1) % 5]
            if opponent_history[i] != expected:
                matches_quincy = False
                break

        if matches_quincy:
            # Counter Quincy by predicting next move in pattern
            next_quincy = quincy_pattern[len(opponent_history) % 5]
            return ideal_response[next_quincy]

    # Strategy 2: Detect Kris (plays what would beat our last move)
    # Kris counters our previous play
    if len(opponent_history) >= 3:
        # Build our own history by reversing what would have led to opponent's plays
        our_history = []
        kris_like = True

        for i in range(2, len(opponent_history)):
            prev_opp = opponent_history[i]
            prev_prev_opp = opponent_history[i-1]

            # What would we have played for Kris to respond with prev_opp?
            # If Kris played P, we played R (Kris counters R with P)
            kris_counter = {'P': 'R', 'S': 'P', 'R': 'S'}
            expected_our_play = kris_counter.get(prev_opp, '')

            # Check if this is consistent with what opponent would have seen
            if i >= 3:
                # Compare with pattern
                if prev_prev_opp == '':
                    continue
                check = kris_counter.get(prev_prev_opp, '')
                our_history.append(check)

        # If we think it's Kris, we need to play what loses to what Kris will play
        # Kris will counter our last move
        if len(our_history) >= 2:
            # What did we just play? (simulate)
            # This is complex, so let's use a simpler heuristic:
            # If opponent consistently counters what would have beaten their previous move
            last_play = opponent_history[-1]
            predicted_kris = ideal_response[last_play]  # Kris counters our last play
            # We want to beat what Kris will play
            return ideal_response[predicted_kris]

    # Strategy 3: Detect Abbey (uses Markov chain on last 2 moves)
    # Abbey tracks patterns of our last 2 moves to predict our next move
    if len(opponent_history) >= 5:
        # Abbey looks at last 2 opponent moves to predict the 3rd
        # We need to anti-predict Abbey's prediction

        # Simulate what Abbey sees
        # Abbey tracks our moves, not opponent's moves
        # We need to reconstruct our moves from opponent's perspective

        # Let's use a different approach: pattern matching on opponent
        # Build frequency table for 2-move sequences
        play_order = {}
        for i in range(1, len(opponent_history) - 1):
            last_two = opponent_history[i] + opponent_history[i + 1]
            if last_two not in play_order:
                play_order[last_two] = {"R": 0, "P": 0, "S": 0}
            if i + 2 < len(opponent_history):
                next_move = opponent_history[i + 2]
                play_order[last_two][next_move] = play_order[last_two].get(next_move, 0) + 1

        # Predict based on last two moves
        if len(opponent_history) >= 2:
            last_two = opponent_history[-2] + opponent_history[-1]
            if last_two in play_order:
                prediction = max(play_order[last_two], key=play_order[last_two].get)
                return ideal_response[prediction]

    # Strategy 4: Detect Mrugesh (plays counter to most frequent move in last 10)
    if len(opponent_history) >= 10:
        last_ten = opponent_history[-10:]

        # Count frequency of each move
        freq = {"R": 0, "P": 0, "S": 0}
        for move in last_ten:
            if move in freq:
                freq[move] += 1

        # Find most frequent
        most_frequent = max(freq, key=freq.get)

        # Mrugesh counters the most frequent
        mrugesh_play = ideal_response[most_frequent]

        # We counter Mrugesh
        return ideal_response[mrugesh_play]

    # Default: use frequency analysis
    if len(opponent_history) >= 4:
        freq = {"R": 0, "P": 0, "S": 0}
        for move in opponent_history[1:]:  # Skip the first empty string
            if move in freq:
                freq[move] += 1

        most_frequent = max(freq, key=freq.get)
        return ideal_response[most_frequent]

    # Fallback
    return 'R'
